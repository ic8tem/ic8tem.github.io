#!/usr/bin/env python3
"""Aggiornamento automatico dei link del sito (programmi e videocorsi).

Lanciato ogni 3 ore da .github/workflows/aggiorna-link.yml, poi tools/build.py rigenera le pagine.
  1. Programmi: legge l'ultima release di ogni repository (src/auto.json) e aggiorna src/releases.json
     (versione e file da scaricare); copia il README inglese aggiornato in src/readmes.
  2. Videocorsi: conta le lezioni nelle pagine del wiki e aggiorna il numero in tools/i18n/*.json.
  3. Video: legge il feed del canale YouTube e aggiunge i video nuovi a src/videos.json ("auto").
  4. Controlla che i video e le playlist del sito esistano ancora e scrive l'esito in report.md.
Si può lanciare anche a mano:  GITHUB_TOKEN=... python3 tools/update.py"""
import json, os, re, sys, urllib.request, urllib.error, xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OWNER = "ic8tem"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
REPORT = os.environ.get("REPORT", "report.md")
changes, problems = [], []


def get(url, api=False):
    h = {"User-Agent": "ic8tem.github.io-updater"}
    if api:
        h["Accept"] = "application/vnd.github+json"
        if TOKEN: h["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        return r.read().decode("utf-8")


def status(url):
    try:
        get(url); return 200
    except urllib.error.HTTPError as e: return e.code
    except Exception: return 0  # rete: non si sa, non è un errore del link


def load(p): return json.load(open(p, encoding="utf-8"))
def save(p, d): open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


cfg = load("src/auto.json")

# ---------- 1. programmi ----------
MAIN = [r"-win(dows)?-x64-setup\.exe$", r"-x86_64\.AppImage$", r"(apple-silicon|osx-arm64)\.dmg$", r"(mac-intel|osx-x64)\.dmg$"]
rel = load("src/releases.json")

def txt2md(txt):
    """README in testo semplice (YAEC lingue/README_xx.txt) -> markdown: titolo, intestazioni, elenchi e link."""
    L = txt.lstrip("\ufeff").replace("\r", "").split("\n"); out = []
    def heading(i, s):
        if not s or len(s) > 60 or s.startswith(("-", "•")) or re.match(r"^\d+[.)]", s): return False
        if s.upper() == s and any(c != c.lower() for c in s): return True          # MAIUSCOLO (alfabeti con maiuscole)
        prev = L[i - 1].strip() if i else ""; nxt = L[i + 1].strip() if i + 1 < len(L) else ""
        return (not prev and bool(nxt) and not re.search(r"[.。:：!?！？،۔।]$", s) and ":" not in s and "：" not in s
                and "http" not in s and not any("a" <= c <= "z" for c in s[:2]))  # scritture senza maiuscole
    url = r"(?<![(<])(https?://[A-Za-z0-9:/?#\[\]@!$&'*+,;=%._~-]*[A-Za-z0-9/#=_~-])"
    for i, line in enumerate(L):
        s = line.strip()
        if re.fullmatch(r"=+", s): continue
        if i == 0: out.append("# " + s); continue
        if heading(i, s): out += ["", "## " + s, ""]; continue
        if re.match(r"^(\d+[.)]|-|•) ", s) and out and out[-1].strip() and not re.match(r"^(\d+[.)]|-|•) ", out[-1].strip()): out.append("")
        if line.startswith("      ") and s: out += ["", "    " + s, ""]; continue
        out.append(re.sub(url, r"<\1>", line))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

for repo, pc in cfg["programs"].items():
    try:
        r = json.loads(get(f"https://api.github.com/repos/{OWNER}/{repo}/releases/latest", api=True))
        # "exclude" in auto.json: file da non mettere nella tabella dei download (per YA-GT impronte, firme e copie senza versione)
        skip = re.compile(pc["exclude"]) if pc.get("exclude") else None
        tag, names = r["tag_name"], [a["name"] for a in r.get("assets", []) if not (skip and skip.search(a["name"]))]
        # "optional" in auto.json: file di "main" che può arrivare dopo (Mac Apple Silicon di NBMODES 1.17.0, 29/12/2026): non blocca i link
        missing = [p for p in pc.get("main", MAIN) if p not in pc.get("optional", []) and not any(re.search(p, n) for n in names)]
        if missing:  # release ancora in caricamento o incompleta: si tiene la precedente
            print(f"{repo} {tag}: mancano i file principali {missing}, resta {rel.get(repo, ['?'])[0]}")
        elif rel.get(repo) != [tag, names]:
            old = rel.get(repo, ["–"])[0]
            rel[repo] = [tag, names]
            changes.append(f"{repo}: {old} → {tag}" if old != tag else f"{repo} {tag}: file della release aggiornati")
    except Exception as e:
        print(f"{repo}: release non letta ({e})")
    if pc.get("readme"):
        try:
            path, _, part = pc["readme"].partition("#")
            md = get(f"https://raw.githubusercontent.com/{OWNER}/{repo}/HEAD/{path}")
            if part:  # README bilingue: si prende solo la parte dopo <a id="english"></a>
                i = md.find(f'<a id="{part}"></a>')
                if i < 0: raise ValueError(f"sezione #{part} non trovata")
                md = md[i + len(f'<a id="{part}"></a>'):].lstrip()
                md = pc.get("readme_head", "") + re.sub(r"^##\s*English\s*\n+", "", md)  # titolo e immagine al posto di "## English"
            dest = f"src/readmes/{repo}.md"
            if md.strip() and md != open(dest, encoding="utf-8").read():
                open(dest, "w", encoding="utf-8").write(md); changes.append(f"{repo}: README aggiornato")
        except Exception as e:
            print(f"{repo}: README non letto ({e})")
    # README dell'autore in altre lingue (per le pagine del sito in quella lingua): "readmes": {"it": "README.md", ...}
    # "FILE#^english" = solo la parte prima di <a id="english"></a> (README bilingue)
    for lang, spec in pc.get("readmes", {}).items():
        try:
            path, _, part = spec.partition("#")
            md = get(f"https://raw.githubusercontent.com/{OWNER}/{repo}/HEAD/{path}")
            if part.startswith("^"):
                i = md.find(f'<a id="{part[1:]}"></a>')
                if i >= 0: md = md[:i].rstrip() + "\n"
            if path.endswith(".txt"): md = txt2md(md)
            md = re.sub(r"(?m)^(\*\*[^*]+\*\*|\[[^\]]+\]\(README[^)]*\))( · (\*\*[^*]+\*\*|\[[^\]]+\]\(README[^)]*\)))+\s*\n", "", md)  # riga dei link alle lingue
            md = "<!-- orig -->\n" + md
            os.makedirs(f"src/readmes/{lang}", exist_ok=True)
            dest = f"src/readmes/{lang}/{repo}.md"
            if md.strip() and (not os.path.exists(dest) or md != open(dest, encoding="utf-8").read()):
                open(dest, "w", encoding="utf-8").write(md); changes.append(f"{repo}: README {lang} aggiornato")
        except Exception as e:
            print(f"{repo}: README {lang} non letto ({e})")
open("src/releases.json", "w", encoding="utf-8").write(json.dumps(rel, ensure_ascii=False))  # stesso formato di prima

# ---------- wiki dei programmi: copia dei testi in src/wiki (aggiunta Claude 27/12/2026) ----------
import filecmp, shutil, subprocess, tempfile
sys.path.insert(0, "tools"); from wiki import WIKIS
def same(a, b):
    c = filecmp.dircmp(a, b, ignore=[".git"])
    return not (c.left_only or c.right_only or c.funny_files or filecmp.cmpfiles(a, b, c.common_files, shallow=False)[1]) and all(same(f"{a}/{d}", f"{b}/{d}") for d in c.common_dirs)
for repo, *_ in WIKIS:
    with tempfile.TemporaryDirectory() as tmp:
        try:
            subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{OWNER}/{repo}.wiki.git", tmp + "/w"], check=True, timeout=300,
                           env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        except Exception as e:
            print(f"{repo}: wiki non letto ({e})"); continue
        shutil.rmtree(tmp + "/w/.git"); dest = f"src/wiki/{repo}"
        if not any(f.endswith(".md") for f in os.listdir(tmp + "/w")): continue  # wiki vuoto: si tiene la copia
        if os.path.isdir(dest) and same(tmp + "/w", dest): continue
        shutil.rmtree(dest, ignore_errors=True); shutil.copytree(tmp + "/w", dest); changes.append(f"{repo}: wiki aggiornato")

# ---------- manuali PDF: copia dai repository in assets/manuali (aggiunta Claude 27/12/2026) ----------
PDF_DIRS = {"nbmodes-ic8tem": ("NBMODES-IC8TEM", {"NBMODES-manuale-": "manual", "": "docs"}), "ya-nec": ("YA-NEC", {"": "doc"}), "ya-rot": ("YA-ROT", {"": "docs"})}
for slug, (repo, dirs) in PDF_DIRS.items():
    new = 0
    for f in sorted(os.listdir(f"assets/manuali/{slug}")):
        d = next(v for k, v in dirs.items() if f.startswith(k)); dest = f"assets/manuali/{slug}/{f}"
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://raw.githubusercontent.com/{OWNER}/{repo}/HEAD/{d}/{f}", headers={"User-Agent": "ic8tem.github.io-updater"}), timeout=60) as r: data = r.read()
        except Exception as e:
            print(f"{repo}: {f} non letto ({e})"); continue
        if data.startswith(b"%PDF") and data != open(dest, "rb").read(): open(dest, "wb").write(data); new += 1
    if new: changes.append(f"{repo}: manuali PDF aggiornati ({new})")

# ---------- 2. lezioni dei videocorsi ----------
for c in cfg.get("courses", []):
    try:
        page = get(f"https://raw.githubusercontent.com/wiki/{OWNER}/{c['repo']}/{c['page']}")
    except Exception as e:
        print(f"wiki {c['repo']}/{c['page']}: non letta ({e})"); continue
    n = len(re.findall(c["heading"], page, re.M))
    if not n: continue
    for f in sorted(os.listdir("tools/i18n")):
        p = f"tools/i18n/{f}"; txt = open(p, encoding="utf-8").read(); k = c["i18n_key"]
        # sostituzione nel testo, per non cambiare il formato del file
        nt = re.sub(r'("%s":\s*"[^"\d]*)\d+' % re.escape(k), lambda m: m.group(1) + str(n), txt, count=1)
        if nt != txt:
            open(p, "w", encoding="utf-8").write(nt)
            if f == "it.json": changes.append(f"{c['repo']}: videocorso ora di {n} lezioni")

# ---------- 3. video nuovi dal canale YouTube ----------
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
def feed(q):
    root = ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?{q}"))
    return [(e.findtext("yt:videoId", namespaces=NS), e.findtext("a:title", namespaces=NS), e.findtext("a:published", namespaces=NS) or "")
            for e in root.findall("a:entry", NS)]

def lang(title):
    s = " " + title.lower() + " "
    if re.search(r"[\(\[ ](it|ita|italiano)[\)\] ]", s) or re.search(r" (della|delle|lezione|come|il|per|nel|con) ", s): return "Italiano"
    if re.search(r"[\(\[ ](en|eng|english)[\)\] ]", s) or re.search(r" (the|how|with|lesson|and|of) ", s): return "English"
    if re.search(r"[぀-ヿ]", title): return "日本語"
    if re.search(r" (los|las|cómo|del) ", s): return "Español"
    if re.search(r" (como|dos|das|não) ", s): return "Português"
    return ""

yt = cfg["youtube"]
vid = load("src/videos.json")
if not yt.get("channel_id"):
    try:
        m = re.search(r'"(?:channelId|externalId)":"(UC[\w-]{22})"', get(f"https://www.youtube.com/watch?v={yt['seed_video']}"))
        if m: yt["channel_id"] = m.group(1); save("src/auto.json", cfg); print("canale YouTube:", m.group(1))
    except Exception as e:
        print(f"canale YouTube non trovato ({e})")
in_playlists = set()
for pl in yt.get("playlists", []):
    try: in_playlists |= {v for v, _, _ in feed(f"playlist_id={pl}")}
    except Exception: pass
if yt.get("channel_id"):
    try:
        known = {v["id"] for v in vid["manual"] + vid["auto"]} | set(vid["ignore"]) | in_playlists
        skip = re.compile(yt.get("skip_title_regex") or r"$^")
        for v, title, pub in feed(f"channel_id={yt['channel_id']}"):
            if v in known or skip.search(title or ""): continue
            l = lang(title)
            vid["auto"].append({"id": v, "title": title, "sub": " · ".join(x for x in (l, pub[:10]) if x), "published": pub})
            changes.append(f"nuovo video: {title} ({v})")
        vid["auto"].sort(key=lambda x: x.get("published", ""), reverse=True)
    except Exception as e:
        print(f"feed del canale non letto ({e})")

# ---------- 4. controllo dei link ----------
for v in vid["manual"] + vid["auto"]:
    if v["id"] in vid["ignore"]: continue
    s = status(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={v['id']}")
    if s in (400, 404): problems.append(f"video non trovato: https://youtu.be/{v['id']} – {v['title']}")
pls = set(yt.get("playlists", []))
for v in vid["manual"]:
    m = re.search(r"list=([\w-]+)", v["url"])
    if m: pls.add(m.group(1))
for src in ("tools/build.py",):
    pls |= set(re.findall(r"list=([\w-]+)", open(src, encoding="utf-8").read()))
for pl in sorted(pls):
    s = status(f"https://www.youtube.com/feeds/videos.xml?playlist_id={pl}")
    if s in (400, 404): problems.append(f"playlist non trovata: https://www.youtube.com/playlist?list={pl}")
save("src/videos.json", vid)

# Claude: 12/12/2026, controllo dei link alle release nelle notizie: ogni releases/tag/vX deve esistere
# e i pulsanti ⬇️ devono andare a releases/latest senza numero di versione (così restano sull'ultima release)
tpl = open("tools/index.tpl.html", encoding="utf-8").read()
for repo, tag in sorted(set(re.findall(r"github\.com/ic8tem/([\w.-]+)/releases/tag/(v[\d.]+)", tpl))):
    try: get(f"https://api.github.com/repos/{OWNER}/{repo}/releases/tags/{tag}", api=True)
    except urllib.error.HTTPError as e:
        if e.code == 404: problems.append(f"release inesistente: https://github.com/{OWNER}/{repo}/releases/tag/{tag}")
    except Exception: pass
for href, label in re.findall(r'<a href="(https://github\.com/ic8tem/[\w.-]+/releases[^"]*)">(⬇️[^<]*)</a>', tpl):
    if not href.endswith("/releases/latest") or re.search(r"\d+\.\d+", label):
        problems.append(f"pulsante di scaricamento non sull'ultima release: {label} → {href}")

# ---------- esito ----------
out = []
if changes: out += ["### Aggiornamenti", *[f"- {c}" for c in changes]]
if problems: out += ["### Link da controllare", *[f"- {p}" for p in problems]]
open(REPORT, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out) or "nessuna novità")
gh_out = os.environ.get("GITHUB_OUTPUT")
if gh_out:
    with open(gh_out, "a") as f:
        f.write(f"changes={len(changes)}\nproblems={len(problems)}\n")
        f.write("summary=" + "; ".join(changes)[:200].replace("\n", " ") + "\n")
