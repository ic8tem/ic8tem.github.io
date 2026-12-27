"""Copia dei wiki di GitHub nel sito (aggiunta Claude, 27/12/2026).

Testi: src/wiki/<repo>/*.md, copiati dai wiki da tools/update.py. Da tools/build.py:
  W = wiki.build(...)   genera wiki/<slug>/<pagina>.html, una pagina per ogni file del wiki, nella sua lingua
  W.url(repo, pagina, lingua, radice, esatta)   indirizzo della copia nel sito, o None
  W.rewrite(html, lingua, radice)   manda alla copia i link ai wiki di GitHub
Il codice HTML dei wiki passa da nh3 (elenco di tag ammessi): un wiki si può modificare da GitHub
e nel sito non deve poter entrare nessuno script."""
import html, os, re, shutil, unicodedata, urllib.parse

WIKIS = [  # repo, slug, nome, lingua dei file senza suffisso
    ("NBMODES-IC8TEM", "nbmodes-ic8tem", "NBMODES-IC8TEM", "it"),
    ("YA-NEC", "ya-nec", "YA-NEC", "it"),
    ("YA-MS", "ya-ms", "YA-MS", "en"),
    ("YAEC", "yaec", "YAEC", "en"),
    ("E-LAYER-ANALYZER", "e-layer-analyzer", "E-LAYER ANALYZER", "en"),
    ("IP-TRX-CTRL", "ip-trx-ctrl", "IP-TRX-CTRL", "en"),
    ("LIVETROPOVHF", "livetropovhf", "LIVETROPOVHF", "it"),
    ("YA-ROT", "ya-rot", "YA-ROT", "it"),
    ("IP-DESK-CTRL", "ip-desk-ctrl", "IP-DESK-CTRL", "it"),
]
# pagine la cui lingua non si ricava dal nome: (lingua, gruppo)
SPECIAL = {
    "NBMODES-IC8TEM": {"Q65-Bessel": ("it", "Q65"), "Q65-Bessel-EN": ("en", "Q65"), "Q65-Bessel-DE": ("de", "Q65"),
                       "Ottimizzazioni": ("it", "Ott"), "Optimizations": ("en", "Ott")},
    "IP-TRX-CTRL": {"Italiano": ("it", "Indice"), "English": ("en", "Indice"), "Español": ("es", "Indice"),
                    "Français": ("fr", "Indice"), "Deutsch": ("de", "Indice")},
}
TAGS = set("a b strong i em s del ins u p br hr div span h1 h2 h3 h4 h5 h6 ul ol li dl dt dd table thead tbody tfoot tr th td caption "
           "img code pre kbd samp var blockquote sub sup small details summary".split())
ATTRS = {"a": {"href", "title"}, "img": {"src", "alt", "title", "width", "height"}, "ol": {"start"}, "details": {"open"},
         "td": {"align", "valign", "colspan", "rowspan", "width"}, "th": {"align", "valign", "colspan", "rowspan", "width"},
         **{t: {"align"} for t in ("p", "div", "h1", "h2", "h3", "h4", "table", "tr")}}
CODE = re.compile(r"(```.*?```|~~~.*?~~~|``.*?``|`[^`\n]*`)", re.S)


def ascii_name(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()).strip("-") or "pagina"


class Wiki:
    def __init__(self, repo, slug, name, base, langs):
        self.repo, self.slug, self.name, self.base = repo, slug, name, base
        self.src = f"src/wiki/{repo}"
        self.text, self.lang, self.group, self.alias = {}, {}, {}, {}
        files = sorted(f[:-3] for f in os.listdir(self.src) if f.endswith(".md"))
        self.sidebar = open(f"{self.src}/_Sidebar.md", encoding="utf-8").read() if "_Sidebar" in files else ""
        suf = re.compile(r"-(%s)$" % "|".join(sorted(langs, key=len, reverse=True)))
        for f in files:
            if f.startswith("_"): continue
            low = re.sub(r"-(pt-BR|zh-TW)$", lambda m: m.group(0).lower(), f)
            if low != f and low in files: self.alias[f.lower()] = low; continue  # doppioni vecchi, diversi solo per le maiuscole
            t = open(f"{self.src}/{f}.md", encoding="utf-8-sig").read().replace("\r", "")
            m, pre = suf.search(f), re.match(r"(IT|EN|DE|FR|ES)-", f)
            if f in SPECIAL.get(repo, {}): l, g = SPECIAL[repo][f]
            elif repo == "IP-TRX-CTRL" and pre: l, g = pre.group(1).lower(), f
            elif m: l, g = m.group(1), f[:m.start()]
            else: l, g = base, f
            self.text[f], self.lang[f], self.group[f] = t, l, g
        self.low = {f.lower(): f for f in self.text}
        # le stesse pagine con nomi diversi nelle varie lingue: stessa posizione nell'indice di ogni lingua
        lists = []
        if repo == "IP-TRX-CTRL":
            lists = [[x for x in self.links(self.text[p]) if re.match(r"[A-Z]{2}-", x)] for p in SPECIAL[repo] if p in self.text]
        elif "<details" in self.sidebar:
            lists = [self.links(b) for b in re.findall(r"<details.*?</details>", self.sidebar, re.S)]
        if lists:
            first = next((x for x in lists if x and self.lang[x[0]] == base), lists[0])
            for x in lists:
                if len(x) == len(first) or all(self.group[a] == self.group[b] for a, b in zip(x, first) if self.group[a] in {self.group[c] for c in first}):
                    for a, b in zip(x, first): self.group[a] = self.group[b]
        # ordine delle pagine: indice laterale, poi pagina iniziale, poi le altre
        order = [self.group[x] for x in ["Home"] * ("Home" in self.text) + self.links(self.sidebar) + (lists[0] if repo == "IP-TRX-CTRL" and lists else [])
                 + self.links(self.text.get("Home", "")) + sorted(self.text)]
        self.order = list(dict.fromkeys(order))
        self.by = {}
        for f in self.text: self.by.setdefault(self.group[f], {}).setdefault(self.lang[f], f)
        self.file = {f: "index.html" if f == "Home" else ascii_name(f) + ".html" for f in self.text}
        assert len({x.lower() for x in self.file.values()}) == len(self.file), repo

    def find(self, target):
        t = urllib.parse.unquote(html.unescape(target)).strip().replace(" ", "-").lower()
        t = t[:-3] if t.endswith(".md") and t not in self.low else t
        t = self.alias.get(t, t)
        t = re.sub(r"^(sværmzone|svermsone)-view-", "sky-view-", t)  # nomi tradotti per sbaglio nei wiki danese e norvegese
        return self.low.get(t.lower())

    def links(self, md):
        out = []
        for a, b in re.findall(r"\[\[([^\]]+)\]\]|\]\(([^)\s]+)\)", md):
            p = self.find((a.split("|")[-1] if a else b).split("#")[0] or "")
            if p and p not in out: out.append(p)
        return out

    def title(self, f):
        t = CODE.sub(lambda m: m.group(0).strip("`") if not m.group(0).startswith("```") else "", self.text[f])
        m = re.search(r"(?m)^#\s+(.+?)\s*#*$", t) or re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        if not m: return f.replace("-", " ")
        x = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<[^>]+>", "", m.group(1)))
        return html.unescape(re.sub(r"[*_`]{1,2}(\S.*?\S|\S)[*_`]{1,2}", r"\1", x)).replace("\\", "").strip()

    def member(self, group, lang):
        g = self.by[group]
        return g.get(lang) or g.get("en") or g.get(self.base) or next(iter(g.values()))


class Wikis:
    def __init__(self, names):
        self.w = {}
        for repo, slug, name, base in WIKIS:
            if os.path.isdir(f"src/wiki/{repo}"): self.w[repo.lower()] = Wiki(repo, slug, name, base, names)

    def url(self, repo, page, lang, root, exact=False):
        w = self.w.get(repo.lower()); f = w and w.find(page or "Home")
        if not f: return None
        if not exact and not w.group[f].startswith(("Videocorso", "Video")): f = w.member(w.group[f], lang)
        return f"{root}wiki/{w.slug}/{w.file[f]}"

    def rewrite(self, page, lang, root):
        def one(m):
            u = self.url(m.group(1), urllib.parse.unquote(m.group(2) or ""), lang, root)
            return f'href="{u}{m.group(3) or ""}"' if u else m.group(0)
        return re.sub(r'href="https://github\.com/ic8tem/([\w.-]+)/wiki(?:/([^"#?/]*))?/?(#[^"]*)?"', one, page)


def build(I, LANGS, RTL, consenso, progs):
    """Genera le pagine. Senza le librerie o senza i testi il sito si costruisce lo stesso e i wiki restano com'erano."""
    names = {l: I[l]["name"] for l in LANGS}
    W = Wikis(names)
    try:
        import nh3
        from markdown_it import MarkdownIt
    except ImportError as e:
        print("wiki: pagine non rigenerate,", e); return W
    mdit = MarkdownIt("gfm-like", {"html": True, "linkify": True, "breaks": False})
    tpl = open("tools/wiki.tpl.html", encoding="utf-8").read()
    # riga con i link alle altre lingue in cima alle pagine: nel sito c'è già il menu delle lingue
    label = re.compile(r"\*\*[^*]+\*\*|\[\[[^\]]+\]\]|\[[^\]]+\]\([^)]+\)")
    known = {n.lower() for n in names.values()} | {"norsk", "中文 (繁體)", "english", "italiano", "deutsch", "français", "español"}

    def is_switch(line):
        parts = label.findall(line)
        labs = [re.sub(r"\]\].*|\]\(.*", "", p.strip("*").lstrip("[")).split("|")[0].strip().lower() for p in parts]
        return len(parts) >= 3 and sum(x in known for x in labs) >= len(labs) - 1 and not line.lstrip().startswith("|")

    for w in W.w.values():
        out = f"wiki/{w.slug}"
        shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        if os.path.isdir(f"{w.src}/immagini"): shutil.copytree(f"{w.src}/immagini", f"{out}/immagini")
        missing = set()
        here = set(w.file.values())

        def href(u, frag=""):
            if re.match(r"(https?:|mailto:|#)", u): return u
            page, _, fr = u.partition("#")
            f = w.find(page)
            if f: return w.file[f] + ("#" + fr.lower() if fr else "")
            if page in here: return u  # già tradotto (link [[...]])
            if page.startswith(("immagini/", "./immagini/")): return page
            missing.add(u); return f"https://github.com/ic8tem/{w.repo}/wiki/{u}"

        for f, text in w.text.items():
            l = w.lang[f]; t = I[l]; up = "../../"; path = "" if l == "it" else l + "/"
            text = "\n".join(x for x in text.split("\n") if not is_switch(x))
            seg = CODE.split(text)
            for i in range(0, len(seg), 2):  # fuori dal codice
                s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: f"[{m.group(1)}]({href((m.group(2) or m.group(1)).strip().replace(' ', '-'))})", seg[i])
                seg[i] = re.sub(r"<(?=/?([^\s<>/:@]+)[^<>:@]*>)", lambda m: m.group(0) if m.group(1).lower() in TAGS or m.group(1).startswith("!--") else "&lt;", s)
            h = nh3.clean(mdit.render("".join(seg)), tags=TAGS, attributes=ATTRS, url_schemes={"http", "https", "mailto"}, link_rel=None)
            h = re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)"', lambda m: m.group(1) + html.escape(href(html.unescape(m.group(2)))) + '"', h)
            h = W.rewrite(h, l, up)
            h = h.replace("<img ", '<img loading="lazy" ').replace("<table", '<div class="tab"><table').replace("</table>", "</table></div>")
            seen = {}
            def anchor(m):
                a = re.sub(r"[^\w\- ]", "", html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip().lower()).replace(" ", "-")
                n = seen.get(a, 0); seen[a] = n + 1
                return f'<h{m.group(1)}{m.group(2)} id="{html.escape(a + (f"-{n}" if n else ""))}">{m.group(3)}</h{m.group(1)}>'
            h = re.sub(r"<h([1-6])([^>]*)>(.*?)</h\1>", anchor, h, flags=re.S)
            others = w.by[w.group[f]]
            opts = "".join(f'<option value="{w.file[others[x]]}"{" selected" if x == l else ""}>{names[x]}</option>' for x in LANGS if x in others)
            alts = "\n".join(f'<link rel="alternate" hreflang="{x}" href="https://ic8tem.github.io/wiki/{w.slug}/{w.file[others[x]]}">' for x in LANGS if x in others)
            nav = []
            for g in w.order:
                p = w.member(g, l)
                if w.lang[p] not in (l, "en", w.base): continue
                la = "" if w.lang[p] == l else f' lang="{w.lang[p]}"'
                nav.append(f'<li><a href="{w.file[p]}"{la}{" aria-current=page" if p == f else ""}>{html.escape(w.title(p))}</a></li>')
            title = w.title(f); e = html.escape
            prog = f'<a href="{up}{path}programs/{w.slug}.html">{e(w.name)}</a>' if w.slug in progs else e(w.name)
            gh = "https://github.com/ic8tem/%s/wiki%s" % (w.repo, "" if f == "Home" else "/" + urllib.parse.quote(f))
            page = tpl.replace("{{temasel}}", temasel(l))
            for k, v in {"TITLE": e(title if title.lower() != w.name.lower() else "Wiki"), "NAME": e(w.name), "LANG": l, "DIR": "rtl" if l in RTL else "ltr", "SLUG": w.slug,
                         "FILE": "" if w.file[f] == "index.html" else w.file[f], "ALTERNATES": alts, "LANGOPTS": opts, "HOME": up + path, "PROG": prog,
                         "WHOME": w.file[w.member(w.group["Home"], l)], "GH": gh, "NAV": "".join(nav), "CONSENSO": "\n".join(consenso(l, up)), "BODY": h}.items():
                page = page.replace("{{%s}}" % k, v) if k != "BODY" else page
            page = re.sub(r"\{\{([a-z]\w+)\}\}", lambda m: e(t[m.group(1)], quote=False), page).replace("{{BODY}}", h)
            open(f"{out}/{w.file[f]}", "w", encoding="utf-8").write(page)
        print(f"wiki/{w.slug}: {len(w.text)} pagine, {len(w.order)} argomenti" + (f", link senza pagina: {sorted(missing)[:6]}" if missing else ""))
    return W
