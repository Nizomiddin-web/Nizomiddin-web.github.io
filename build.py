#!/usr/bin/env python3
"""i18n/*.json matnlaridan uch tildagi sahifani yig'adi: index.html, ru/index.html, en/index.html"""
import html, json, re, urllib.parse
from pathlib import Path

ROOT = Path(__file__).parent
LANGS = {"uz": ("O'zbekcha", "UZ"), "ru": ("Русский", "RU"), "en": ("English", "EN")}
TG, GH = "https://t.me/nizomiddin_maniyev", "https://github.com/Nizomiddin-web"
REPOS = [("alifbo28", "Python", 2026), ("juftingnitop_bot", "Python", 2026), ("ustoz_shogirt_bot", "Python", 2026),
         ("stockinventory", "Odoo", 2025), ("pkt2statbot", "Python", 2025), ("taxy-app", "Django", 2024),
         ("digital-studio-vue", "Vue", 2024), ("cargo_app", "Django", 2023)]
STACK = [("ERP", "Odoo 18, Odoo 19, OWL, QWeb, PostgreSQL"), ("Backend", "Python, FastAPI, Django, aiogram, Redis"),
         ("AI", "Claude, OpenAI, Gemini, pgvector, MCP, n8n"), ("Frontend", "JavaScript, TypeScript, Vue, Tailwind")]


def clean(v):
    """To'g'ri apostroflar (o‘, g‘, ma’lumot) va HTML uchun xavfsiz matn."""
    if isinstance(v, str):
        v = re.sub(r"(?<!Odo)([oOgG])'(?=[a-z])", r"\1‘", v).replace("'", "’")
        return html.escape(v, quote=True)
    if isinstance(v, list): return [clean(x) for x in v]
    if isinstance(v, dict): return {k: clean(x) for k, x in v.items()}
    return v


def tab(kind, i, inner, cls=""):
    on = i == 0
    return (f'<button role="tab" id="{kind}{i}" class="{cls}" aria-controls="{kind}p{i}" '
            f'aria-selected="{str(on).lower()}"{"" if on else " tabindex=-1"}>{inner}</button>')


def page(lang):
    t = clean(json.loads((ROOT / "i18n" / f"{lang}.json").read_text("utf-8")))
    base = "" if lang == "uz" else "../"
    icon = lambda name: f'<img src="{base}img/{name}.webp" alt="" width="84" height="84">'
    href = lambda l: base + ("" if l == "uz" else l + "/") or "./"
    langs = "".join(f'<a href="{href(l)}" lang="{l}" hreflang="{l}" title="{clean(n)}"'
                    f'{" aria-current=page" if l == lang else ""}>{s}</a>' for l, (n, s) in LANGS.items())
    ids = ["odoo", "ogriq", "ai", "github", "aloqa"]
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    pairs = lambda rows: "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)

    tiles = "\n".join(tab("a", i, f'{icon(k)}<span>{n}</span>', "tile") for i, (k, n, _) in enumerate(t["apps"]))
    apps = "\n".join(
        f'<div class="app" role="tabpanel" id="ap{i}" aria-labelledby="a{i}"><h3>{icon(k)}{n}</h3><ul>'
        + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in works) + "</ul></div>"
        for i, (k, n, works) in enumerate(t["apps"]))
    quotes = "\n".join(tab("q", i, p[0]) for i, p in enumerate(t["pains"]))
    face = f'<i class="ava"><img src="{base}img/nizomiddin.webp" alt=""></i>'
    talks = "\n".join(
        f'<div class="talk" role="tabpanel" id="qp{i}" aria-labelledby="q{i}"><p class="them">{q}</p>'
        f'<div class="me">{face}<p>{ask}</p></div>'
        f'<div class="me">{face}<div class="fix"><p>{t["solve"]}</p><ul>{"".join(f"<li>{x}</li>" for x in fix)}</ul></div></div>'
        f'<a class="btn" href="{TG}?text={urllib.parse.quote(html.unescape(t["hello"] + " " + q))}">{t["pain_cta"]}</a></div>'
        for i, (q, ask, fix) in enumerate(t["pains"]))
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["steps"])
    shots = "".join(f'<img src="{base}img/screen-{i+1}.webp" alt="{t["screen_alt"]}: {a}" data-at="{i}" width="1500" height="{h}" loading="lazy">'
                    for i, ((a, _), h) in enumerate(zip(t["screens"], (835, 1065, 1148))))
    shot_tabs = "".join(f'<button type="button" aria-pressed="{str(i == 0).lower()}"><b>{a}</b><span>{b}</span></button>'
                        for i, (a, b) in enumerate(t["screens"]))
    flow = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["flow"])
    ai = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["ai"])
    repos = "".join(f'<li><a href="{GH}/{n}"><b>{n}</b><span>{d}</span><i>{k}</i><time>{y}</time></a></li>'
                    for (n, k, y), d in zip(REPOS, t["repos"]))

    return f"""<!DOCTYPE html>
<!-- build.py yaratgan. Matnni i18n/{lang}.json da o'zgartiring. -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#56294d">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@500;700;800&family=Golos+Text:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{base}style.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#asosiy">{t["skip"]}</a>
<header class="top">
<a class="logo" href="#bosh">N. Maniyev</a>
<nav aria-label="{t["nav_label"]}">{nav}</nav>
<div class="langs" role="group" aria-label="{t["lang_label"]}">{langs}</div>
</header>
<main id="asosiy">

<section class="hero" id="bosh">
<div class="hello">
<h1>Nizomiddin Maniyev</h1>
<p class="role">{t["role"]}</p>
<p class="lead">{t["lead"]}</p>
<p class="actions"><a class="btn" href="#ogriq">{t["cta"]}</a><a class="link" href="{TG}">{t["write"]}</a></p>
</div>
<div class="portrait" id="portrait"><div class="frame"><img src="{base}img/nizomiddin.webp" alt="{t["photo"]}" width="1280" height="1280" fetchpriority="high"></div></div>
</section>

<section class="launcher" id="odoo">
<div class="head"><h2>{t["apps_h"]}</h2><p>{t["apps_p"]}</p></div>
<div class="desk">
<div class="tiles" id="tiles" role="tablist" aria-label="{t["apps_h"]}">
{tiles}
</div>
<div class="window" id="window">
{apps}
</div>
</div>
</section>

<section class="pains" id="ogriq">
<div class="head"><h2>{t["pains_h"]}</h2><p>{t["pains_p"]}</p></div>
<div class="pain-grid">
<div class="quotes" id="quotes" role="tablist" aria-label="{t["pains_label"]}">
{quotes}
</div>
<div class="talks">
{talks}
</div>
</div>
</section>

<section class="process" id="jarayon">
<div class="head"><h2>{t["steps_h"]}</h2><p>{t["steps_p"]}</p></div>
<ol id="steps">{steps}</ol>
</section>

<section class="screens" id="ekranlar">
<div class="screen-text"><h2>{t["screens_h"]}</h2><p>{t["screens_p"]}</p><div class="picks" id="picks">{shot_tabs}</div></div>
<div class="stack" id="stack">{shots}</div>
</section>

<section class="ai" id="ai">
<div class="head"><h2>{t["ai_h"]}</h2><p>{t["ai_p"]}</p></div>
<div class="agent"><h3>{t["agent"][0]}</h3><p>{t["agent"][1]}</p></div>
<ol class="flow">{flow}</ol>
<ul class="ai-list">{ai}</ul>
</section>

<section class="gh" id="github">
<div class="head"><h2>{t["gh_h"]}</h2><p>{t["gh_p"]}</p></div>
<ul class="repos">{repos}</ul>
<p class="more"><a class="link" href="{GH}?tab=repositories">{t["gh_all"]}</a></p>
<div class="two">
<div><h3>{t["closed_h"]}</h3><dl>{pairs(t["closed"])}</dl></div>
<div><h3>{t["stack_h"]}</h3><dl>{pairs(STACK)}</dl></div>
</div>
</section>

<section class="contact" id="aloqa">
<h2>{t["end_h"]}</h2>
<p>{t["end_p"]}</p>
<p class="actions"><a class="btn" href="{TG}">{t["write"]}</a><a class="link" href="{GH}">{t["gh_me"]}</a></p>
</section>
</main>
<script src="{base}main.js"></script>
</body>
</html>
"""


for lang in LANGS:
    out = ROOT / ("" if lang == "uz" else lang) / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang), "utf-8")
    print(out.relative_to(ROOT))
