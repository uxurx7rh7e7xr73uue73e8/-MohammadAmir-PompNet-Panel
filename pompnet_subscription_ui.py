#!/usr/bin/env python3
"""Adds premium POMP NET typography and visual polish to the existing info page."""
from pathlib import Path
import re
import py_compile
import tempfile

target = Path("/app/main.py")
if not target.is_file():
    raise SystemExit("POMP NET subscription UI: /app/main.py not found")
source = target.read_text(encoding="utf-8")

# Railway terminates public HTTPS on 443; make that public subscription port explicit.
old_sub_url = 'sub_url = f"https://{host}/sub/{uid}"'
new_sub_url = 'sub_url = f"https://{host}:443/sub/{uid}"'
if source.count(old_sub_url) == 1:
    source = source.replace(old_sub_url, new_sub_url, 1)
elif new_sub_url not in source:
    raise SystemExit("POMP NET subscription UI: expected subscription URL builder not found")

match = re.search(r'(?m)^    info_html = f"""', source)
if not match:
    raise SystemExit("POMP NET subscription UI: info_html template not found")
start = match.end()
end = source.find('"""', start)
if end < 0:
    raise SystemExit("POMP NET subscription UI: info_html closing delimiter not found")
html = source[start:end]

if "POMP NET MOHAMMAD" not in html or "pompnet-sub-mark" not in html:
    raise SystemExit("POMP NET subscription UI: expected branded subscription page is missing")

marker = 'id="pompnet-subscription-special-style"'
if marker not in html:
    if "</head>" not in html:
        raise SystemExit("POMP NET subscription UI: head element missing")
    font_link = '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">\n'
    premium_style = """<style id="pompnet-subscription-special-style">
/* POMP NET MOHAMMAD — premium subscription identity */
:root {{ --pn-violet:#963cff; --pn-blue:#168cff; --pn-ink:#070510; }}
html,body {{ font-family:'Vazirmatn','Space Grotesk',sans-serif !important; }}
body {{ background:radial-gradient(ellipse at 12% 0%,rgba(117,48,210,.22),transparent 38%),radial-gradient(ellipse at 92% 8%,rgba(22,140,255,.16),transparent 34%),#050509 !important; }}
.card,.section,.stat,.hero {{ background:linear-gradient(145deg,rgba(22,17,39,.97),rgba(8,10,22,.97)) !important; border-color:rgba(151,89,255,.24) !important; box-shadow:0 14px 42px rgba(0,0,0,.30),inset 0 1px 0 rgba(255,255,255,.04) !important; }}
.brand-mark {{ filter:drop-shadow(0 0 18px rgba(150,60,255,.38)); }}
.brand-name {{ color:#c4a5ff !important; letter-spacing:1.6px; }}
.brand-sub {{ color:#80baff !important; letter-spacing:.4px; }}
h1,.section-title h2 {{ font-family:'Vazirmatn',sans-serif !important; letter-spacing:-.3px; }}
.btn {{ background:linear-gradient(105deg,#7432df,#168cff) !important; box-shadow:0 8px 26px rgba(110,57,230,.30) !important; }}
.btn.secondary {{ background:linear-gradient(105deg,#4f2c9f,#7432df) !important; }}
.ring-progress {{ stroke:#963cff !important; }}
.badge,.vip {{ border-color:rgba(150,60,255,.38) !important; }}
.field,.link-row,.qr-box,.server {{ border-color:rgba(150,60,255,.18) !important; }}
.footer b {{ color:#c4a5ff !important; }}
@media(max-width:620px) {{ .brand-mark {{ transform:scale(.96); }} .section {{ border-radius:19px !important; }} }}
.pn-planet-caption{{position:relative;z-index:1;display:grid;gap:5px;max-width:420px;margin:12px 0 0;padding:10px 13px;border:1px solid rgba(150,60,255,.24);border-radius:13px;background:rgba(12,8,25,.58);backdrop-filter:blur(8px)}}
.pn-planet-caption strong{{font-size:11px;color:#d9c5ff}}
.pn-planet-caption span{{font-size:10px;line-height:1.9;color:#b8accb}}
@media(max-width:620px){{.pn-planet-caption{{max-width:calc(100% - 58px);margin-top:8px}}.pn-planet-caption span{{font-size:9px}}}}
.pn-live-planet{{position:absolute;z-index:0;top:24px;right:26px;width:104px;height:104px;pointer-events:none;opacity:.92;filter:drop-shadow(0 0 24px rgba(139,53,255,.28))}}
.pn-planet-core{{position:absolute;inset:23px;border-radius:50%;background:radial-gradient(circle at 30% 26%,#e6d9ff 0 3%,#a879ff 12%,#6734bf 38%,#24134f 72%,#080510 100%);box-shadow:inset -12px -8px 18px rgba(0,0,0,.58),0 0 28px rgba(139,53,255,.42)}}
.pn-planet-core:after{{content:"";position:absolute;inset:8px 3px;border-radius:50%;border:1px solid rgba(220,198,255,.20);transform:rotate(-25deg)}}
.pn-orbit{{position:absolute;inset:13px 0;border:1px solid rgba(197,164,255,.65);border-radius:50%;transform:rotate(-28deg);animation:pnOrbitSpin 8s linear infinite}}
.pn-orbit-two{{inset:4px 8px;border-color:rgba(22,140,255,.45);transform:rotate(55deg);animation:pnOrbitSpin 12s linear infinite reverse}}
.pn-planet-moon{{position:absolute;top:14px;left:19px;width:9px;height:9px;border-radius:50%;background:linear-gradient(135deg,#fff,#8fcaff 60%,#6336b5);box-shadow:0 0 14px rgba(143,202,255,.85);animation:pnMoonFloat 4s ease-in-out infinite}}
@keyframes pnOrbitSpin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}
@keyframes pnMoonFloat{{0%,100%{{translate:0 0}}50%{{translate:5px -5px}}}}
@media(max-width:620px){{.pn-live-planet{{top:14px;right:14px;width:76px;height:76px;opacity:.72}}.pn-planet-core{{inset:18px}}.pn-orbit{{inset:9px 0}}.pn-orbit-two{{inset:3px 6px}}}}
@media(prefers-reduced-motion:reduce){{.pn-orbit,.pn-planet-moon{{animation:none}}}}
</style>"""
    html = html.replace("</head>", font_link + premium_style + "</head>", 1)

# Decorative animated orbital planet; visual-only and independent from connection status.
planet_marker = 'class="pn-live-planet"'
if planet_marker not in html:
    hero_anchor = '<section class="card hero">'
    if html.count(hero_anchor) != 1:
        raise SystemExit("POMP NET subscription UI: hero anchor not found exactly once")
    planet_markup = '''<section class="card hero">\n    <div class="pn-live-planet" aria-hidden="true"><span class="pn-orbit pn-orbit-one"></span><span class="pn-orbit pn-orbit-two"></span><span class="pn-planet-core"></span><span class="pn-planet-moon"></span></div>\n    <div class="pn-planet-caption" role="note"><strong>🌌 سیاره اختصاصی POMP NET MOHAMMAD</strong><span>نمایش فضایی متحرک با مدارهای چرخان و قمر شناور؛ این جلوه صرفاً گرافیکی است و وضعیت اتصال یا ترافیک را نشان نمی‌دهد.</span></div>'''
    html = html.replace(hero_anchor, planet_markup, 1)

updated = source[:start] + html + source[end:]
if updated != source:
    with tempfile.TemporaryDirectory(prefix="pompnet-sub-ui-") as folder:
        candidate = Path(folder) / "main.py"
        candidate.write_text(updated, encoding="utf-8")
        py_compile.compile(str(candidate), doraise=True)
    target.write_text(updated, encoding="utf-8")

py_compile.compile(str(target), doraise=True)
print("POMP NET subscription page: brand, fonts and premium style verified.")
