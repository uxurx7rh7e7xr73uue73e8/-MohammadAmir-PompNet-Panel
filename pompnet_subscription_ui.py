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
/* Red heartbeat signature — visual-only, never represents real connectivity */
.pn-heartbeat{{display:flex;align-items:center;gap:10px;position:relative;z-index:2;width:min(100%,360px);margin:14px 0 2px;padding:9px 12px;border:1px solid rgba(255,55,83,.25);border-radius:14px;background:linear-gradient(100deg,rgba(40,8,18,.62),rgba(12,9,20,.62));box-shadow:0 0 24px rgba(255,35,65,.07),inset 0 1px rgba(255,255,255,.035)}}
.pn-heartbeat svg{{width:100%;height:25px;overflow:visible;filter:drop-shadow(0 0 5px rgba(255,55,83,.85))}}
.pn-heartbeat path{{fill:none;stroke:#ff3655;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:420;stroke-dashoffset:420;animation:pnHeartTrace 2.2s ease-in-out infinite}}
.pn-heartbeat b{{flex:0 0 auto;color:#ff7185;font-size:9px;letter-spacing:1.4px;white-space:nowrap}}
.pn-heartbeat-dot{{width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:#ff3655;box-shadow:0 0 12px #ff3655;animation:pnHeartBeat 1.15s ease-in-out infinite}}
@keyframes pnHeartTrace{{0%{{stroke-dashoffset:420;opacity:.35}}55%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:.75}}}}
@keyframes pnHeartBeat{{0%,100%{{transform:scale(.78);opacity:.65}}18%{{transform:scale(1.35);opacity:1}}32%{{transform:scale(.9)}}48%{{transform:scale(1.18);opacity:1}}}}
@media(max-width:620px){{.pn-heartbeat{{max-width:100%;gap:7px;padding:8px 9px}}.pn-heartbeat b{{font-size:8px}}}}
@media(prefers-reduced-motion:reduce){{.pn-heartbeat path,.pn-heartbeat-dot{{animation:none!important;stroke-dashoffset:0}}}}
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
    planet_markup = '''<section class="card hero">\n    <div class="pn-live-planet" aria-hidden="true"><span class="pn-orbit pn-orbit-one"></span><span class="pn-orbit pn-orbit-two"></span><span class="pn-planet-core"></span><span class="pn-planet-moon"></span></div>\n    <div class="pn-planet-caption" role="note"><strong>🌌 POMP NET MOHAMMAD</strong><span>جهان اختصاصی شما؛ سیاره، مدارهای زنده و نورهای فضایی با طراحی مستقل.</span></div>
    <div class="pn-heartbeat" aria-label="جلوه گرافیکی ضربان قلب"><span class="pn-heartbeat-dot"></span><b>LIVE SIGNATURE</b><svg viewBox="0 0 360 28" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14 H76 L88 14 L98 5 L108 23 L120 2 L132 14 H165 L176 14 L184 10 L191 18 L200 14 H360"/></svg></div>'''
    html = html.replace(hero_anchor, planet_markup, 1)


    cosmic_style = """<style id="pompnet-cosmic-experience">
/* POMP NET MOHAMMAD — cinematic subscription entrance; presentation only */
.pn-cosmic-intro{{position:fixed;inset:0;z-index:99999;display:grid;place-items:center;overflow:hidden;background:radial-gradient(ellipse at 50% 46%,rgba(0,218,230,.12),transparent 34%),radial-gradient(ellipse at 50% 100%,rgba(78,55,180,.16),transparent 48%),#03060b;opacity:1;visibility:visible;transition:opacity .85s ease,visibility .85s ease}}
.pn-cosmic-intro.pn-exit{{opacity:0;visibility:hidden;pointer-events:none}}
.pn-cosmic-stars,.pn-cosmic-stars:before,.pn-cosmic-stars:after{{position:absolute;inset:-30%;content:"";pointer-events:none;background-image:radial-gradient(1px 1px at 12% 18%,rgba(170,255,255,.9) 50%,transparent 100%),radial-gradient(1px 1px at 78% 24%,rgba(150,180,255,.8) 50%,transparent 100%),radial-gradient(2px 2px at 44% 72%,rgba(255,255,255,.7) 50%,transparent 100%),radial-gradient(1px 1px at 88% 81%,rgba(70,235,255,.8) 50%,transparent 100%);background-size:230px 230px;animation:pnStarDrift 24s linear infinite}}
.pn-cosmic-stars:before{{transform:translate(70px,35px) scale(1.3);opacity:.45;animation-duration:34s}}
.pn-cosmic-stars:after{{transform:translate(-45px,-60px) scale(.8);opacity:.55;animation-duration:18s}}
.pn-cosmic-stage{{position:relative;width:min(78vw,360px);aspect-ratio:1;display:grid;place-items:center;filter:drop-shadow(0 0 42px rgba(0,214,230,.17))}}
.pn-cosmic-planet{{position:absolute;width:43%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 30% 23%,#eaffff 0 2%,#9afcff 8%,#28c9d8 25%,#087b9e 48%,#102b58 73%,#050b19 100%);box-shadow:inset -22px -18px 34px rgba(0,0,0,.7),inset 8px 7px 18px rgba(255,255,255,.22),0 0 35px rgba(41,222,238,.36),0 0 95px rgba(58,118,255,.22);animation:pnPlanetPulse 4.8s ease-in-out infinite}}
.pn-cosmic-planet:before{{content:"";position:absolute;inset:10% 3%;border-radius:50%;background:repeating-linear-gradient(165deg,transparent 0 13px,rgba(160,255,255,.10) 14px 16px,transparent 18px 28px);filter:blur(2px);transform:rotate(-18deg);opacity:.7}}
.pn-cosmic-orbit{{position:absolute;width:92%;height:34%;border:1px solid rgba(104,246,255,.72);border-radius:50%;transform:rotate(-24deg);box-shadow:0 0 14px rgba(72,229,255,.18),inset 0 0 12px rgba(72,229,255,.08);animation:pnOrbitTravel 8s linear infinite}}
.pn-cosmic-orbit.pn-two{{width:108%;height:47%;border-color:rgba(132,150,255,.48);transform:rotate(53deg);animation-duration:13s;animation-direction:reverse}}
.pn-cosmic-orbit.pn-three{{width:78%;height:25%;border-color:rgba(255,255,255,.25);transform:rotate(76deg);animation-duration:17s}}
.pn-cosmic-moon{{position:absolute;width:13px;height:13px;left:10%;top:38%;border-radius:50%;background:radial-gradient(circle at 30% 25%,#fff,#7df8ff 45%,#2383d9);box-shadow:0 0 18px #42eaff;animation:pnMoonPath 7s ease-in-out infinite}}
.pn-cosmic-flare{{position:absolute;width:9px;height:9px;right:13%;top:24%;border-radius:50%;background:#c9b9ff;box-shadow:0 0 18px #9a8cff;animation:pnMoonPath 5s ease-in-out infinite reverse}}
.pn-cosmic-wordmark{{position:absolute;bottom:2%;text-align:center;display:grid;gap:9px;letter-spacing:.42em;color:#e8fdff;font:700 12px/1.5 system-ui,sans-serif;text-shadow:0 0 18px rgba(91,238,255,.38)}}
.pn-cosmic-wordmark small{{font:500 10px/1.5 'Vazirmatn',sans-serif;letter-spacing:.12em;color:#9bb8c8}}
.pn-cosmic-progress{{width:110px;height:2px;margin:5px auto 0;background:linear-gradient(90deg,transparent,#52f2f2,#8d85ff,transparent);transform-origin:center;animation:pnProgress 1.65s ease-in-out both}}
.pn-intro-heart{{display:flex;align-items:center;gap:8px;width:190px;margin:4px auto 0;color:#ff526c}}
.pn-intro-heart i{{width:6px;height:6px;border-radius:50%;background:#ff3655;box-shadow:0 0 12px #ff3655;animation:pnHeartBeat 1.15s ease-in-out infinite}}
.pn-intro-heart svg{{width:100%;height:19px;filter:drop-shadow(0 0 5px rgba(255,54,85,.8))}}
.pn-intro-heart path{{fill:none;stroke:#ff3655;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:300;stroke-dashoffset:300;animation:pnHeartTrace 2s ease-in-out infinite}}
@keyframes pnStarDrift{{from{{transform:translateY(0)}}to{{transform:translateY(90px)}}}}
@keyframes pnOrbitTravel{{from{{rotate:0deg}}to{{rotate:360deg}}}}
@keyframes pnMoonPath{{0%,100%{{translate:0 0}}50%{{translate:17px -13px}}}}
@keyframes pnPlanetPulse{{0%,100%{{scale:1;filter:saturate(1)}}50%{{scale:1.045;filter:saturate(1.25)}}}}
@keyframes pnProgress{{0%{{scaleX(0);opacity:.2}}70%{{scaleX(1);opacity:1}}100%{{scaleX(1);opacity:0}}}}
@media(max-width:620px){{.pn-cosmic-stage{{width:min(84vw,330px)}}.pn-cosmic-wordmark{{bottom:0;font-size:11px}}}}
@media(prefers-reduced-motion:reduce){{.pn-cosmic-intro,.pn-cosmic-stars,.pn-cosmic-planet,.pn-cosmic-orbit,.pn-cosmic-moon,.pn-cosmic-flare,.pn-cosmic-progress,.pn-intro-heart i,.pn-intro-heart path{{animation:none!important;transition:none!important;stroke-dashoffset:0}}}}
</style>"""
    if "pompnet-cosmic-experience" not in html:
        html = html.replace("</head>", cosmic_style + "\n</head>", 1)

    intro_markup = """<div id="pn-cosmic-intro" class="pn-cosmic-intro" role="status" aria-label="POMP NET MOHAMMAD">
  <div class="pn-cosmic-stars" aria-hidden="true"></div>
  <div class="pn-cosmic-stage" aria-hidden="true">
    <span class="pn-cosmic-orbit"></span><span class="pn-cosmic-orbit pn-two"></span><span class="pn-cosmic-orbit pn-three"></span>
    <span class="pn-cosmic-planet"></span><span class="pn-cosmic-moon"></span><span class="pn-cosmic-flare"></span>
    <div class="pn-cosmic-wordmark">POMP NET MOHAMMAD<small>YOUR PRIVATE NETWORK UNIVERSE</small><span class="pn-cosmic-progress"></span><span class="pn-intro-heart"><i></i><svg viewBox="0 0 260 24" preserveAspectRatio="none" aria-hidden="true"><path d="M0 12 H70 L80 12 L90 4 L100 20 L110 2 L122 12 H150 L160 12 L168 8 L176 16 L185 12 H260"/></svg></span></div>
  </div>
</div>
<script id="pn-cosmic-intro-script">
(function(){{var intro=document.getElementById("pn-cosmic-intro");if(!intro)return;var delay=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches?120:1900;window.setTimeout(function(){{intro.classList.add("pn-exit");window.setTimeout(function(){{if(intro&&intro.parentNode)intro.parentNode.removeChild(intro);}},900);}},delay);}})();
</script>"""
    if 'id="pn-cosmic-intro"' not in html:
        if "<body>" not in html:
            raise SystemExit("POMP NET subscription UI: body anchor missing; refusing cosmetic injection")
        html = html.replace("<body>", "<body>\n" + intro_markup, 1)

updated = source[:start] + html + source[end:]
if updated != source:
    with tempfile.TemporaryDirectory(prefix="pompnet-sub-ui-") as folder:
        candidate = Path(folder) / "main.py"
        candidate.write_text(updated, encoding="utf-8")
        py_compile.compile(str(candidate), doraise=True)
    target.write_text(updated, encoding="utf-8")

py_compile.compile(str(target), doraise=True)
print("POMP NET subscription page: brand, fonts and premium style verified.")
