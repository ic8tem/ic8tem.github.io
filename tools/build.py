#!/usr/bin/env python3
"""Builds the program pages (programs/*.html) from the English READMEs in src/readmes
and the download table (assets/downloads.js) from src/releases.json.
Run from the repository root:  python3 tools/build.py"""
import json, re, html, os, markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

PROGS = [  # file, repo, slug, title, tagline
    ("HAM-RADAR", "HAM-RADAR", "ham-radar", "HAM-RADAR", "Finder of new amateur radio software"),
    ("NBMODES-IC8TEM", "NBMODES-IC8TEM", "nbmodes-ic8tem", "NBMODES-IC8TEM", "Narrow-band digital modes – modified WSJT-X"),
    ("YA-NEC", "YA-NEC", "ya-nec", "YA-NEC", "Yet Another NEC – NEC-2 antenna simulator"),
    ("YA-MS", "YA-MS", "ya-ms", "YA-MS", "Yet Another MS – meteor scatter"),
    ("YA-PING", "YA-PING", "ya-ping", "YA-PING", "Meteor scatter MSK144, FSK441, JTMS, ISCAT, JT6M – MSHV view and YA-MS"),
    ("YAEC", "YAEC", "yaec", "YAEC", "Yet Another EME Calc"),
    ("E-LAYER-ANALYZER", "E-LAYER-ANALYZER", "e-layer-analyzer", "E-LAYER ANALYZER", "VHF propagation via the E layer"),
    ("IP-TRX-CTRL", "IP-TRX-CTRL", "ip-trx-ctrl", "IP-TRX-CTRL", "Remote control of your HF radio"),
    ("LIVETROPOVHF", "LIVETROPOVHF", "livetropovhf", "LIVETROPOVHF", "Live VHF/UHF tropospheric propagation"),
    ("ya-gt", "ya-gt", "ya-gt", "YA-GT", "Spots of your callsign, LoTW and logs on a layered map"),
    ("YA-ROT", "YA-ROT", "ya-rot", "YA-ROT", "Antenna rotator control with an azimuthal map"),
    ("YA-PROP", "YA-PROP", "ya-prop", "YA-PROP", "HF propagation from your station with VOACAP on a layered map"),
    ("YA-CONTEST", "YA-CONTEST", "ya-contest", "YA-CONTEST", "Yet Another Contest logger – HF, VHF and microwaves"),
]
TRANSLATED = {"E-LAYER-ANALYZER", "IP-TRX-CTRL", "YA-ROT", "YA-PING", "YA-CONTEST"}

def fix_links(md, repo):
    blob = f"https://github.com/ic8tem/{repo}/blob/main/"
    raw = f"https://raw.githubusercontent.com/ic8tem/{repo}/main/"
    def absu(u, img):
        if re.match(r"^(https?:|mailto:|#)", u): return u
        if u.startswith("../../"): return f"https://github.com/ic8tem/{repo}/" + u[6:]
        return (raw if img else blob) + u.lstrip("./")
    md = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f"![{m.group(1)}]({absu(m.group(2), True)})", md)
    md = re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f"[{m.group(1)}]({absu(m.group(2), False)})", md)
    md = re.sub(r'src="([^"]+)"', lambda m: f'src="{absu(m.group(1), True)}"', md)
    md = re.sub(r'href="([^"]+)"', lambda m: f'href="{absu(m.group(1), bool(re.search(r"\.(png|jpe?g|gif)$", m.group(1))))}"', md)
    return md

# ---------- download table ----------
SYS = [  # key, Italian label, English label
    ("win64", "Windows 10/11 a 64 bit", "Windows 10/11 64-bit"),
    ("win32", "Windows 10/11 a 32 bit", "Windows 10/11 32-bit"),
    ("winarm", "Windows su ARM (PC Snapdragon)", "Windows on ARM (Snapdragon PCs)"),
    ("win7_64", "Windows 7 SP1, 8, 8.1 a 64 bit", "Windows 7 SP1, 8, 8.1 64-bit"),
    ("win7_32", "Windows 7 SP1, 8, 8.1 a 32 bit", "Windows 7 SP1, 8, 8.1 32-bit"),
    ("mac_arm", "macOS Apple Silicon (M1-M4)", "macOS Apple Silicon (M1-M4)"),
    ("mac_intel", "macOS Intel", "macOS Intel"),
    ("deb64", "Debian, Ubuntu, Mint (x86_64)", "Debian, Ubuntu, Mint (x86_64)"),
    ("rpm64", "Fedora, openSUSE (x86_64)", "Fedora, openSUSE (x86_64)"),
    ("arch64", "Arch, Manjaro, EndeavourOS (x86_64)", "Arch, Manjaro, EndeavourOS (x86_64)"),
    ("slack64", "Slackware (x86_64)", "Slackware (x86_64)"),
    ("alpine64", "Alpine Linux (x86_64)", "Alpine Linux (x86_64)"),
    ("lin64", "Qualsiasi Linux x86_64 (AppImage, portatile)", "Any Linux x86_64 (AppImage, portable)"),
    ("lin32", "Linux a 32 bit su PC (i686)", "32-bit PC Linux (i686)"),
    ("rpi64", "Raspberry Pi OS a 64 bit", "Raspberry Pi OS 64-bit"),
    ("rpi32", "Raspberry Pi OS a 32 bit", "Raspberry Pi OS 32-bit"),
    ("linarm64", "Qualsiasi Linux ARM64 (AppImage, portatile)", "Any Linux ARM64 (AppImage, portable)"),
    ("rpmarm", "Fedora, openSUSE su ARM", "Fedora, openSUSE on ARM"),
    ("archarm", "Arch Linux ARM", "Arch Linux ARM"),
    ("slackarm", "Slackware ARM64", "Slackware ARM64"),
    ("alpinearm", "Alpine Linux ARM64", "Alpine Linux ARM64"),
    ("armv7", "Schede Linux armv7l (ARM a 32 bit)", "Linux armv7l boards (32-bit ARM)"),
    ("freebsd", "FreeBSD (sperimentale)", "FreeBSD (experimental)"),
    ("openbsd", "OpenBSD (non provato)", "OpenBSD (not tested)"),
    ("other", "Altro (sorgenti, gestori di pacchetti)", "Other (sources, package managers)"),
]
KIND = {"setup": ("installatore", "installer", True), "portable": ("portatile", "portable", True),
        "dmg": ("immagine disco .dmg", ".dmg disk image", True), "app": ("solo l'app (.zip)", "app only (.zip)", True),
        "appimage": ("AppImage", "AppImage", True), "deb": ("pacchetto .deb", ".deb package", False),
        "rpm": ("pacchetto .rpm", ".rpm package", False), "arch": ("pacchetto Arch", "Arch package", False),
        "txz": ("pacchetto Slackware", "Slackware package", False), "zip": ("archivio zip", "zip archive", True),
        "src": ("sorgenti", "sources", False), "flatpak": ("pacchetto Flatpak", "Flatpak bundle", False), "mgr": ("manifesti winget/scoop/chocolatey", "winget/scoop/chocolatey manifests", False)}

def classify(n):
    s = n.lower()
    if "sorgenti" in s or s.endswith("-source.zip"): return ["other"], "src"
    if "gestori" in s: return ["other"], "mgr"
    kind = ("setup" if s.endswith("setup.exe") else "dmg" if s.endswith(".dmg") else "app" if s.endswith("-app.zip")
            else "appimage" if s.endswith(".appimage") else "deb" if s.endswith(".deb") else "rpm" if s.endswith(".rpm")
            else "arch" if s.endswith(".pkg.tar.zst") else "txz" if s.endswith(".txz")
            else "portable" if ("portatile" in s or "raspberry-pi" in s or re.search(r"-(linux|alpine|freebsd|openbsd|netbsd)-[\w]+\.tar\.gz$", s)) else "zip")
    if "legacy" in s and "ham-radar" in s: return ["mac_intel"], kind  # Mac Intel vecchi: niente tasto principale
    if re.search(r"-win(dows)?7-x64", s): return ["win7_64"], kind
    if re.search(r"-win(dows)?7-x86", s): return ["win7_32"], kind
    if re.search(r"-win(dows)?-x64", s): return ["win64"], kind
    if re.search(r"-win(dows)?-x86", s): return ["win32"], kind
    if re.search(r"-win(dows)?-arm64", s): return ["winarm"], kind
    if "apple-silicon" in s or "osx-arm64" in s or "macos-arm64" in s: return ["mac_arm"], kind
    if "mac-intel" in s or "osx-x64" in s or "macos-x86_64" in s: return ["mac_intel"], kind
    if re.search(r"-x86_64-portatile\.tar\.gz$", s): return ["lin64"], kind  # NBMODES-IC8TEM
    if s.endswith(("_i386.deb", ".i686.rpm", "-i586-1_ic8tem.txz")): return ["lin32"], kind  # HAM-RADAR
    if s.endswith("-arm-1_ic8tem.txz"): return ["rpi32", "armv7"], kind
    if s.endswith("_amd64.deb"): return ["deb64"], kind
    if s.endswith("_arm64.deb"): return ["rpi64"], kind
    if s.endswith("_armhf.deb"): return ["rpi32", "armv7"], kind
    if s.endswith(".flatpak"): return (["linarm64"] if "aarch64" in s else ["lin64"]), "flatpak"
    if s.endswith(".x86_64.rpm"): return ["rpm64"], kind
    if s.endswith(".aarch64.rpm") or s.endswith(".armv7hl.rpm"): return (["rpmarm", "armv7"] if "armv7" in s else ["rpmarm"]), kind
    if kind == "arch": return (["archarm"] if "aarch64" in s else ["arch64"]), kind
    if kind == "txz": return (["slackarm"] if "aarch64" in s else ["slack64"]), kind
    if kind == "appimage": return (["linarm64"] if "aarch64" in s else ["lin64"]), kind
    if "alpine-x64" in s or "musl-x64" in s: return ["alpine64"], kind
    if "alpine-arm64" in s or "musl-arm64" in s: return ["alpinearm"], kind
    if "raspberry-pi-64bit" in s: return ["rpi64"], kind
    if "raspberry-pi-32bit" in s: return ["rpi32"], kind
    if "freebsd" in s: return ["freebsd"], kind
    if "openbsd" in s: return ["openbsd"], kind
    if "linux-armv7l" in s: return ["armv7"], kind
    if "linux-arm64" in s: return ["linarm64", "rpi64", "slackarm"], kind
    if "linux-arm" in s: return ["rpi32", "armv7"], kind
    if "linux-x64" in s: return ["lin64"], kind
    if "linux-x86" in s: return ["lin32"], kind
    return ["other"], kind

rel = json.load(open("src/releases.json", encoding="utf-8"))
NAME = {"E-LAYER-ANALYZER": "E-LAYER ANALYZER", "ya-gt": "YA-GT"}  # nome mostrato, se diverso dal repository
rows = []
for prog, (tag, names) in rel.items():
    for n in names:
        systems, kind = classify(n)
        rows.append({"p": NAME.get(prog, prog), "v": tag.lstrip("v"), "s": systems, "k": kind, "f": n,
                     "e": " ".join(dict((x[0], x[2] + " " + x[1]) for x in SYS)[k] for k in systems),
                     "u": f"https://github.com/ic8tem/{prog}/releases/download/{tag}/{n}"})
unk = [r["f"] for r in rows if r["s"] == ["other"] and r["k"] not in ("src", "mgr")]
if unk: print("UNCLASSIFIED:", unk)
js = ("// generated by tools/build.py from src/releases.json\n"
      f"window.DL_AUTO={json.dumps({k: v[2] for k, v in KIND.items()})};\n"
      f"window.DL={json.dumps(rows, ensure_ascii=False)};\n")
open("assets/downloads.js", "w", encoding="utf-8").write(js)
print("assets/downloads.js", len(rows), "files")

# ---------- home page in every language ----------
LANGS = ["it", "en", "fr", "de", "es", "pt", "pt-br", "hi", "ja", "zh", "zh-tw", "id",  # le 38 lingue dei programmi
         "ru", "uk", "pl", "cs", "sk", "sl", "hu", "ro", "el", "nl", "sv", "da", "nb", "is", "et", "lv", "lt",
         "tr", "ar", "he", "ur", "bn", "th", "ko", "tl", "af"]
RTL = {"ar", "he", "ur"}
EN = json.load(open("tools/i18n/en.json", encoding="utf-8"))
def load(l):  # una voce che manca in una lingua (per esempio una notizia non ancora tradotta) si prende dall'inglese
    t = json.load(open(f"tools/i18n/{l}.json", encoding="utf-8"))
    return {k: ({**EN[k], **t[k]} if isinstance(EN[k], dict) and k in t else t.get(k, EN[k])) for k in EN} | {k: v for k, v in t.items() if k not in EN}
I = {l: load(l) for l in LANGS}

# ---------- scelta sui cookie e pagina privacy (aggiunta Claude 24/12/2026) ----------
# testi in tools/consenso/<lingua>.txt, una voce per riga nell'ordine di CONS_KEYS; privacy.html esiste in ogni lingua
PRIVACY_DATE = "27/12/2026"  # da aggiornare quando cambia il testo dell'informativa
CONS_KEYS = ["title", "text", "no", "yes", "link", "change", "intro", "upd", "who_h", "who", "what_h", "what", "li1", "li2", "li3", "li4",
             "what2", "ck_h", "ck_ga", "ck_choice", "ck_lang", "chg_h", "chg", "rec_h", "rec", "rec_l", "oth_h", "oth", "rig_h", "rig"]
for l in LANGS:
    lines = open(f"tools/consenso/{l}.txt", encoding="utf-8").read().strip().split("\n")
    if len(lines) != len(CONS_KEYS) or not all(x.strip() for x in lines): raise ValueError(f"tools/consenso/{l}.txt: {len(lines)} righe, ne servono {len(CONS_KEYS)}")
    I[l].update({"c_" + k: v.strip() for k, v in zip(CONS_KEYS, lines)})
# palette dei colori (aggiunta Claude 27/12/2026): nomi e voce dell'informativa in tools/palette.txt, scelta nel cookie «palette» (assets/tema.js)
PAL = {x.split("|")[0]: x.strip().split("|")[1:] for x in open("tools/palette.txt", encoding="utf-8") if x.strip()}
if set(PAL) != set(LANGS) or any(len(v) != 8 for v in PAL.values()): raise ValueError("tools/palette.txt incompleto")
for l in LANGS: I[l]["pal_ck"] = PAL[l][7]
def temasel(l):
    return (f'<select class="langsel temasel" aria-label="{html.escape(PAL[l][0])}" title="{html.escape(PAL[l][0])}">'
            + "".join(f'<option value="{v}">{html.escape(n)}</option>' for v, n in zip(("notte", "nero", "blu", "verde", "viola", "chiaro"), PAL[l][1:7])) + "</select>")
def consenso(l, root):  # (link nel piè di pagina, banner con lo script)
    c = lambda k: html.escape(I[l]["c_" + k])
    priv = f'{root}{"" if l == "it" else l + "/"}privacy.html'
    return (f'<p class="pie"><a href="{priv}">{c("link")}</a><button type="button" class="cambia-consenso">{c("change")}</button></p>',
            f'<section class="consenso" id="consenso" aria-labelledby="consenso-t" tabindex="-1" hidden><div class="testo"><strong id="consenso-t">{c("title")}</strong>'
            f'<p>{c("text")} <a href="{priv}">{c("link")}</a></p></div><div class="scelte"><button type="button" id="consenso-no">{c("no")}</button>'
            f'<button type="button" id="consenso-si">{c("yes")}</button></div></section>\n<script src="{root}assets/consenso.js?v=1"></script>')
PRIV = open("tools/privacy.tpl.html", encoding="utf-8").read()
for l in LANGS:
    root = "" if l == "it" else "../"
    opts = "".join(f'<option value="{root}{"" if x == "it" else x + "/"}privacy.html"{" selected" if x == l else ""}>{I[x]["name"]}</option>' for x in LANGS)
    alts = "\n".join(f'<link rel="alternate" hreflang="{x}" href="https://ic8tem.github.io/{"" if x == "it" else x + "/"}privacy.html">' for x in LANGS)
    out = (PRIV.replace("{{temasel}}", temasel(l)).replace("{{LANG}}", l).replace("{{DIR}}", "rtl" if l in RTL else "ltr").replace("{{ROOT}}", root).replace("{{DATE}}", PRIVACY_DATE)
               .replace("{{LANGOPTS}}", opts).replace("{{ALTERNATES}}", alts).replace("{{CONSENSO}}", "\n".join(consenso(l, root))))
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: html.escape(I[l][m.group(1)]), out)
    dest = "privacy.html" if l == "it" else f"{l}/privacy.html"
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
print("privacy.html x", len(LANGS))

# ---------- wiki dei programmi copiati da GitHub (aggiunta Claude 27/12/2026) ----------
import sys
sys.path.insert(0, "tools"); import wiki
wiki.temasel = temasel
WIKI = wiki.build(I, LANGS, RTL, consenso, {p[2] for p in PROGS})

# ---------- program pages, one per language ----------
# Body: src/readmes/<lang>/<file>.md (translation, first line "<!-- src: <sha1 of the English README> -->"),
# otherwise the English README src/readmes/<file>.md with a note. Italian lives at programs/, the others at <lang>/programs/.
import hashlib
PAGE = open("tools/program.tpl.html", encoding="utf-8").read()
def prep(md, repo):
    md = re.sub(r"(?m)^\[Italiano\]\(README\.md\).*\n", "", md)       # language switcher of the README
    md = re.sub(r"(?m)^!\[[^\]]*\]\([^)]*splash[^)]*\)\s*\n", "", md)  # niente immagine di avvio (splash) nelle pagine: solo schermate vere
    md = re.sub(r"^<!-- src: \w+ -->\n", "", md)
    return markdown.markdown(fix_links(md, repo), extensions=["tables", "fenced_code", "md_in_html", "sane_lists"])
for fname, repo, slug, title, tag in PROGS:
    en_md = open(f"src/readmes/{fname}.md", encoding="utf-8").read()
    en_sha = hashlib.sha1(en_md.encode("utf-8")).hexdigest()[:12]
    for l in LANGS:
        t = I[l]; e = lambda k: html.escape(t[k], quote=False)
        tp = f"src/readmes/{l}/{fname}.md"; artdir = ""
        if os.path.exists(tp):
            md = open(tp, encoding="utf-8").read()
            m = re.match(r"<!-- src: (\w+) -->", md)
            if md.startswith("<!-- orig -->"): note = e("pg_note_orig")  # README originale (italiano) preso da GitHub
            else: note = e("pg_note_tr") + ("" if m and m.group(1) == en_sha else " " + e("pg_note_old"))
            md = re.sub(r"^<!-- orig -->\n", "", md)
        else:
            md = en_md; artdir = ' lang="en" dir="ltr"' if l in RTL else ' lang="en"'
            note = e("pg_note_en") if l != "en" else ("This page is an English translation of the program's README, which on GitHub is in Italian."
                                                      if fname in TRANSLATED else "This page is the English README of the program on GitHub.")
        path = "" if l == "it" else f"{l}/"
        opts = "".join(f'<option value="{"../../" if l != "it" else "../"}{"" if x == "it" else x + "/"}programs/{slug}.html"{" selected" if x == l else ""}>{I[x]["name"]}</option>' for x in LANGS)
        alts = "\n".join(f'<link rel="alternate" hreflang="{x}" href="https://ic8tem.github.io/{"" if x == "it" else x + "/"}programs/{slug}.html">' for x in LANGS)
        wk = WIKI.url(repo, "Home", l, "../" if l == "it" else "../../")
        out = (PAGE.replace("{{temasel}}", temasel(l)).replace("{{WIKI}}", f'<a class="btn" href="{wk}">📖 Wiki</a>' if wk else "").replace("{{TITLE}}", html.escape(title)).replace("{{TAG}}", html.escape(t.get(f"tag_{slug}", tag)))
                   .replace("{{REPO}}", repo).replace("{{SLUG}}", slug).replace("{{NOTE}}", f'<p class="note">{note}</p>')
                   .replace("{{LANG}}", l).replace("{{DIR}}", "rtl" if l in RTL else "ltr").replace("{{PATH}}", path)
                   .replace("{{ROOT}}", "../" if l == "it" else "../../").replace("{{CONSENSO}}", "\n".join(consenso(l, "../" if l == "it" else "../../")))
                   .replace("{{LANGOPTS}}", opts).replace("{{ARTDIR}}", artdir).replace("{{ALTERNATES}}", alts).replace("{{BODY}}", WIKI.rewrite(prep(md, repo), l, "../" if l == "it" else "../../")))
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: e(m.group(1)), out)
        dest = f"{path}programs/{slug}.html"
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(out)
    print("programs/%s.html" % slug, "x", len(LANGS))
# ---------- articoli (italiano e inglese; dalle altre lingue si apre quello inglese) ----------
# testo in src/articles/<slug>.<it|en>.html, titolo e riassunto nelle chiavi i18n
ARTICLES = [("nbmodes-ottimizzazioni", "ott_t", "ott_p")]
ART = open("tools/article.tpl.html", encoding="utf-8").read()
for slug, tk, dk in ARTICLES:
    for l in ("it", "en"):
        t = I[l]; path = "" if l == "it" else f"{l}/"; up = "../" if l == "it" else "../../"
        opts = "".join(f'<option value="{up}{"" if x == "it" else x + "/"}articoli/{slug}.html"{" selected" if x == l else ""}>{I[x]["name"]}</option>' for x in ("it", "en"))
        alts = "\n".join(f'<link rel="alternate" hreflang="{x}" href="https://ic8tem.github.io/{"" if x == "it" else x + "/"}articoli/{slug}.html">' for x in ("it", "en"))
        out = (ART.replace("{{temasel}}", temasel(l)).replace("{{TITLE}}", html.escape(t[tk])).replace("{{DESC}}", html.escape(t[dk])).replace("{{SLUG}}", slug)
                  .replace("{{LANG}}", l).replace("{{DIR}}", "ltr").replace("{{PATH}}", path).replace("{{ROOT}}", up).replace("{{CONSENSO}}", "\n".join(consenso(l, up)))
                  .replace("{{LANGOPTS}}", opts).replace("{{ALTERNATES}}", alts).replace("{{BODY}}", open(f"src/articles/{slug}.{l}.html", encoding="utf-8").read()))
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: html.escape(t[m.group(1)], quote=False), out)
        os.makedirs(f"{path}articoli", exist_ok=True)
        open(f"{path}articoli/{slug}.html", "w", encoding="utf-8").write(out)
ver = {NAME.get(p, p): t.lstrip("v") for p, (t, _) in rel.items()}
AUTO = json.load(open("src/auto.json", encoding="utf-8"))["programs"]
def main_files(repo):
    tag, names = rel[repo]
    pick = lambda pat: next((n for n in names if re.search(pat, n)), None)   # un file mancante (per es. Mac non compilato) si salta
    pats = AUTO.get(repo, {}).get("main") or [r"-win(dows)?-x64-setup\.exe$", r"-x86_64\.AppImage$", r"(apple-silicon|osx-arm64)\.dmg$", r"(mac-intel|osx-x64)\.dmg$"]
    return [(lab, f) for lab, f in ((lab, pick(p)) for lab, p in zip(("Windows", "Linux", "macOS Apple Silicon", "macOS Intel"), pats)) if f], tag
# Manuali PDF copiati nel sito (assets/manuali/<slug>/), aggiunta Claude 23/12/2026.
# slug: [(chiave dell'etichetta, {lingua del manuale: file})]; si sceglie la lingua della pagina,
# poi l'inglese, poi l'italiano; se la lingua è diversa da quella della pagina si aggiunge (EN) / (IT).
_NBM = "ca da de en es et fr hr hu it ja lv pl pt pt_BR ru sv tr uk zh zh_TW".split()
MANUALS = {
    "nbmodes-ic8tem": [("man_user", {m.replace("_", "-").lower(): f"NBMODES-manuale-{m}.pdf" for m in _NBM}),
                       ("man_wp", {"en": "NBMODES-manuale-wp-en.pdf", "it": "NBMODES-manuale-wp-it.pdf"}),
                       ("man_dec", {"it": "DECODIFICA-MODI.pdf"}),
                       ("nq65bes_h", {m: f"Q65-BESSEL-{m}.pdf" for m in ("it", "en", "de")})],
    "ya-nec": [("man_user", {"it": "Manuale_d_uso.pdf"}), ("man_calc", {"it": "Manuale_di_calcolo_e_delle_fonti.pdf"}),
               ("man_cit", {"it": "Citazioni.pdf"})],
    "ya-rot": [("nyarot100_r", {"it": "YA-ROT-Raspberry-server.pdf"}), ("nyarot100_a", {"it": "YA-ROT-Arduino-ESP32.pdf"})],
}
def manual_links(slug, l, root, e):
    out = []
    for key, files in MANUALS.get(slug, []):
        ml = l if l in files else ("en" if "en" in files else "it")
        suf = "" if ml == l else f" ({ml.upper()})"
        out.append(f'<a class="pdf" href="{root}assets/manuali/{slug}/{files[ml]}">📄 {e(key)}{suf}</a>')
    return "".join(out)

CARDS = [  # repo, slug, name, tag key or fixed tag, description key, extra links
    ("HAM-RADAR", "ham-radar", "HAM-RADAR", "@tag_ham-radar", "d_hamradar", []),  # primo in alto (richiesta utente 29/12/2026)
    ("YA-NEC", "ya-nec", "YA-NEC", "Yet Another NEC", "d_yanec", [("https://github.com/ic8tem/YA-NEC/wiki/Videocorso", "course_link_it"), ("https://github.com/ic8tem/YA-NEC/wiki/Videocorso-en", "course_link_en")]),
    ("NBMODES-IC8TEM", "nbmodes-ic8tem", "NBMODES-IC8TEM", "@tag_nbm", "d_nbm", []),
    ("YA-MS", "ya-ms", "YA-MS", "Yet Another MS", "d_yams", []),
    ("YA-PING", "ya-ping", "YA-PING", "MSK144 · FSK441 · JTMS · ISCAT · JT6M", "d_yaping", []),
    ("YAEC", "yaec", "YAEC", "Yet Another EME Calc", "d_yaec", [("https://github.com/ic8tem/YAEC/wiki/Manuals", "yaec_manuals")]),
    ("E-LAYER-ANALYZER", "e-layer-analyzer", "E-LAYER ANALYZER", "@tag_ela", "d_ela", []),
    ("IP-TRX-CTRL", "ip-trx-ctrl", "IP-TRX-CTRL", "@tag_ip", "d_ip", []),
    ("LIVETROPOVHF", "livetropovhf", "LIVETROPOVHF", "Live VHF/UHF tropo", "d_ltv", [("https://www.youtube.com/playlist?list=PLbNitGQIwVXQ", "ltv_course")]),
    ("ya-gt", "ya-gt", "YA-GT", "@tag_yagt", "d_yagt", []),
    ("YA-ROT", "ya-rot", "YA-ROT", "@tag_yarot", "d_yarot", []),
    ("YA-PROP", "ya-prop", "YA-PROP", "@tag_yaprop", "d_yaprop", []),
    ("YA-CONTEST", "ya-contest", "YA-CONTEST", "Yet Another Contest logger", "d_yacontest", []),
]
# band plan: columns and, for every program card, first and last column, colour, label key and badge
BANDS = ["0-24", "28", "40", "50", "70", "144", "222", "432", "1296", "2.3G", "5.7G", "10G", "24G", "47G", "76G", "µW", "QO-100"]
QO = len(BANDS) - 1  # QO-100: colonna a parte, dopo le microonde
QO100 = {"HAM-RADAR", "NBMODES-IC8TEM", "ya-gt"}  # programmi usabili su QO-100 (gli altri no, nemmeno quelli con «µW»)
BANDPLAN = {  # repo: (from, to, colour, label key, badge)
    "HAM-RADAR": (0, 15, "#1f8a7d", "w_hamradar", "0 MHz → µW + QO-100"),  # tutte le bande (richiesta utente)
    "NBMODES-IC8TEM": (0, 15, "#c0392b", "w_nbm", "1.8 MHz → µW + QO-100"),  # tutte le bande (richiesta utente)
    "YA-NEC": (0, 15, "#2f6fe0", "w_yanec", "0 MHz → µW"),
    "YA-MS": (1, 7, "#0e9f74", "w_yams", "28 → 432 MHz"),
    "YA-PING": (1, 7, "#c08a12", "w_yaping", "28 → 432 MHz"),
    "YAEC": (3, 12, "#7b52e0", "w_yaec", "50 MHz → 24 GHz"),
    "E-LAYER-ANALYZER": (1, 5, "#d4601c", "w_ela", "28 → 144 MHz"),
    "LIVETROPOVHF": (5, 11, "#0a8aa8", "w_ltv", "144 MHz → 10 GHz"),
    "IP-TRX-CTRL": (0, 14, "#4b5d78", "w_ip", "0 → 76 GHz"),
    "ya-gt": (0, 8, "#b8456b", "w_yagt", "HF → 1296 MHz + QO-100"),
    "YA-ROT": (0, 15, "#8a6d2f", "w_yarot", "0 MHz → µW"),
    "YA-PROP": (0, 3, "#2f7d6d", "w_yaprop", "1.8 → 50 MHz"),
    "YA-CONTEST": (0, 15, "#5a7d1f", "w_yacontest", "1.8 MHz → 241 GHz"),
}
VID = json.load(open("src/videos.json", encoding="utf-8"))
VIDS = ([(f"https://youtu.be/{v['id']}", v["id"], v["title"].replace("{", "{{").replace("}", "}}"), v.get("sub", "").replace("{", "{{").replace("}", "}}"))
         for v in VID["auto"] if v["id"] not in VID["ignore"]]
        + [(v["url"], v["id"], v["title"], v["sub"]) for v in VID["manual"] if v["id"] not in VID["ignore"]])
TPL = open("tools/index.tpl.html", encoding="utf-8").read()
for l in LANGS:
    t = I[l]; root = "" if l == "it" else "../"; path = "" if l == "it" else f"{l}/"
    e = lambda k: html.escape(t[k], quote=False)
    cards = []
    for repo, slug, name, tag, dk, extra in CARDS:
        files, rtag = main_files(repo)
        tg = e(tag[1:]) if tag.startswith("@") else tag
        dl = "".join(f'<a href="https://github.com/ic8tem/{repo}/releases/download/{rtag}/{f}">⬇️ {lab}</a>' for lab, f in files)
        allsys = e("ela_bsd") if repo == "E-LAYER-ANALYZER" else e("all_sys")
        links = (f'<a href="programs/{slug}.html">{e("full_desc")}</a><a href="?p={repo}#download">{e("all_files")}</a><a href="https://github.com/ic8tem/{repo}">GitHub</a>'
                 + (f'<a href="{WIKI.url(repo, "Home", l, root)}">📖 Wiki</a>' if WIKI.url(repo, "Home", l, root) else "")
                 + "".join(f'<a href="{u}">{e(k)}</a>' for u, k in extra) + manual_links(slug, l, root, e) + '<a class="kofi" href="https://ko-fi.com/ic8tem">☕ Ko-fi</a>')
        img = f'<img loading="lazy" src="{root}assets/shots/{slug}.jpg" alt="{name}">'
        b0, b1, _, _, badge = BANDPLAN[repo]
        qo = f' data-qo="{QO}"' if repo in QO100 else ""
        cards.append(f'    <article class="show" id="p-{slug}" data-b0="{b0}" data-b1="{b1}"{qo}>\n      <figure class="screen">{img}</figure>\n      <div class="txt">\n'
                     f'        <h3 class="pname">{name}</h3>\n        <div class="tag">{tg} <span class="ver">{rtag.lstrip("v")}</span> <span class="bbadge">{badge}</span></div>\n'
                     f'        <p>{e(dk)}</p>\n        <div class="dl">{dl}<a class="all" href="?p={repo}#download">{allsys}</a></div>\n        <div class="links">{links}</div>\n      </div>\n    </article>')
    bandbtns = "".join(f'<button type="button" class="bp-b" data-i="{i}">{b}</button>' for i, b in enumerate(BANDS))
    rows = []
    for repo, slug, name, *_ in CARDS:
        b0, b1, col, wk, _ = BANDPLAN[repo]
        qo = f' data-qo="{QO}"' if repo in QO100 else ""
        qobar = f'<span class="bp-bar bp-qo" style="grid-column:{QO + 2};background:{col}" role="img" aria-label="QO-100" title="QO-100">✓</span>' if qo else ""
        rows.append(f'    <div class="bp-row bp-prog" data-b0="{b0}" data-b1="{b1}"{qo}><a class="bp-lab" href="#p-{slug}">{name}</a>'
                    f'<span class="bp-bar" style="grid-column:{b0 + 2}/{b1 + 3};background:{col}">{e(wk)}</span>{qobar}</div>')
    vids = "\n".join(f'    <a class="vid" href="{u}"><img loading="lazy" src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt=""><div>{html.escape(a.format(**t))}<small>{html.escape(b.format(**t))}</small></div></a>' for u, vid, a, b in VIDS)
    opts = "".join(f'<option value="{x}"{" selected" if x == l else ""}>{I[x]["name"]}</option>' for x in LANGS)
    alts = "\n".join(f'<link rel="alternate" hreflang="{x}" href="https://ic8tem.github.io/{"" if x == "it" else x + "/"}">' for x in LANGS)
    jsT = json.dumps({"js": t["js"], "sys": t["sys"], "kind": t["kind"]}, ensure_ascii=False)
    out = TPL
    fontlink = f'<link rel="stylesheet" href="{root}assets/fonts/plex.css?v=1">'
    clink, cbox = consenso(l, root)
    rep = {"temasel": temasel(l), "fontlink": fontlink, "CONSENSO_LINK": clink, "CONSENSO_BOX": cbox, "dir": "rtl" if l in RTL else "ltr", "lang": l, "root": root, "path": path, "cards": "\n".join(cards), "videos": vids, "langopts": opts, "bandbtns": bandbtns, "bandrows": "\n".join(rows), "alternates": alts, "jsT": jsT,
           "art_ott": "articoli/nbmodes-ottimizzazioni.html" if l == "it" else root + "en/articoli/nbmodes-ottimizzazioni.html"}
    for k, v in rep.items(): out = out.replace("{{" + k + "}}", v)
    def sub(m):
        k = m.group(1)
        if k not in t: raise KeyError(f"{l}: {k}")
        return e(k)
    out = re.sub(r"\{\{(\w+)\}\}", sub, out)
    out = WIKI.rewrite(out, l, root)
    dest = "index.html" if l == "it" else f"{l}/index.html"
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    print(dest, len(out))
