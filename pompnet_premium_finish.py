#!/usr/bin/env python3
from pathlib import Path
import os, py_compile, re, tempfile
MAIN=Path("/app/main.py")
PAGES=("LANDING_HTML","LOGIN_HTML","DASHBOARD_HTML","PUBLIC_SUB_HTML")
STYLE_MARKER="pompnet-premium-theme-v3"
DOCK_MARKER='data-pn-social-dock="v1"'
STYLE=r"""<style id="pompnet-premium-theme-v3">
:root{color-scheme:dark;--pn-obsidian:#060907;--pn-emerald:#36d6a0;--pn-gold:#d8b66a;--pn-violet:#a78bfa;--pn-red:#ff465c;--pn-text:#f6f2e7;--pn-muted:#aaa99e;--pn-line:rgba(216,182,106,.24)}
html,body{background-color:var(--pn-obsidian)!important;color:var(--pn-text)!important}
body{background-image:radial-gradient(900px 520px at 88% -8%,rgba(216,182,106,.14),transparent 62%),radial-gradient(720px 460px at 4% 24%,rgba(54,214,160,.13),transparent 64%),radial-gradient(650px 420px at 55% 110%,rgba(167,139,250,.13),transparent 66%),linear-gradient(160deg,#060907,#090e0a 58%,#060907)!important;color:var(--pn-text)!important}
.main,.content,.dashboard,.sidebar,.sidebar.open,.mob-bar{background-color:rgba(6,9,7,.96)!important}
.top,.hero,.card,.section,.stat,.qr-box,.server,.field,.link-row,.table-wrap,.modal,.panel,.settings-card,.user-card{border-color:var(--pn-line)!important;background-color:rgba(13,19,14,.91)!important;box-shadow:0 18px 52px rgba(0,0,0,.32),inset 0 1px rgba(255,255,255,.035)!important;backdrop-filter:blur(14px)}
.hero,#pompnet-super-jinx-banner{background-image:radial-gradient(ellipse at 92% 0%,rgba(216,182,106,.16),transparent 48%),radial-gradient(ellipse at 0% 100%,rgba(54,214,160,.12),transparent 52%),linear-gradient(125deg,rgba(18,31,22,.98),rgba(8,12,10,.98))!important;border-color:rgba(216,182,106,.34)!important;background-size:180% 180%!important;animation:pnPremiumAurora 18s ease-in-out infinite}
h1,h2,h3,h4,.title,.section-title{color:var(--pn-text)!important;text-shadow:0 0 18px rgba(216,182,106,.10)}
.brand-name,.brand-sub,.brand-title,.logo-text{background:linear-gradient(100deg,#f3e2b4 0%,#36d6a0 42%,#c2a8ff 78%,#f3e2b4 100%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:var(--pn-gold)!important;animation:pnPremiumText 8s linear infinite;text-shadow:none!important}
.brand-mark,.logo,.logo-box,.stat-icon{border-color:rgba(216,182,106,.32)!important;background:linear-gradient(135deg,rgba(54,214,160,.20),rgba(216,182,106,.18),rgba(167,139,250,.20))!important;box-shadow:0 0 28px rgba(54,214,160,.12),inset 0 1px rgba(255,255,255,.10)!important}
.btn,button.btn,a.btn,.btn.primary,.primary,button.primary{position:relative;overflow:hidden;border:1px solid rgba(216,182,106,.42)!important;background:linear-gradient(108deg,#15996b 0%,#d8b66a 56%,#9272dc 100%)!important;color:#07110b!important;font-weight:900!important;box-shadow:0 10px 28px rgba(54,214,160,.15),0 0 18px rgba(216,182,106,.08)!important;transition:transform .2s ease,filter .2s ease,box-shadow .2s ease}
.btn:hover,button.btn:hover,a.btn:hover,.primary:hover{transform:translateY(-2px);filter:brightness(1.08);box-shadow:0 14px 34px rgba(54,214,160,.22)!important}
.btn.secondary,.secondary,button.secondary{background:rgba(255,255,255,.045)!important;border:1px solid rgba(216,182,106,.25)!important;color:var(--pn-text)!important}
.field,input,select,textarea{background-color:rgba(4,8,5,.82)!important;color:var(--pn-text)!important;border-color:rgba(54,214,160,.22)!important}
input:focus,select:focus,textarea:focus,.field:focus-within{border-color:rgba(216,182,106,.68)!important;box-shadow:0 0 0 3px rgba(216,182,106,.10),0 0 24px rgba(54,214,160,.08)!important}
.nav-item,.nav-link,.bottom .nav{color:#c8c9bc!important}
.nav-item:hover,.nav-item.active,.nav-item.on,.nav-link.active{color:#f5e4b7!important;background:linear-gradient(100deg,rgba(54,214,160,.13),rgba(216,182,106,.10),rgba(167,139,250,.10))!important}
.badge,.vip,.pill,.status{border-color:rgba(54,214,160,.28)!important;background:rgba(54,214,160,.08)!important;color:#baf3d9!important}
a:not(.btn):not(.pn-social-dock a){color:#e6c77e}
a:not(.btn):not(.pn-social-dock a):hover{color:#65e8b6}
.brand-name:after{background:linear-gradient(90deg,transparent,#36d6a0,#d8b66a,#a78bfa,transparent)!important;background-size:220% 100%!important;animation:pnPremiumSweep 5s linear infinite!important}
#pompnet-super-jinx-banner .pn-jinx-status,.pn-heartbeat,.pompnet-login-heartbeat{border-color:rgba(255,70,92,.26)!important}
.pn-social,.pn-social-link{border-color:rgba(216,182,106,.25)!important}
.pn-social{background:linear-gradient(125deg,rgba(54,214,160,.08),rgba(216,182,106,.08),rgba(167,139,250,.08))!important}
.pn-social-link{background:rgba(255,255,255,.035)!important;color:var(--pn-text)!important}
.pn-social-link b{color:var(--pn-gold)!important}.pn-social-link:hover{border-color:rgba(54,214,160,.62)!important}
.pn-social-note,.muted,.sub,.label{color:var(--pn-muted)}
.pn-social-dock{position:fixed;right:18px;bottom:20px;z-index:100000;direction:rtl;font-family:inherit;max-width:min(360px,calc(100vw - 28px))}
.pn-social-dock summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;padding:12px 16px;border:1px solid rgba(216,182,106,.48);border-radius:999px;background:linear-gradient(110deg,#15996b,#d8b66a 58%,#9272dc);color:#07110b;font-size:12px;font-weight:900;box-shadow:0 12px 32px rgba(0,0,0,.4),0 0 22px rgba(54,214,160,.16)}
.pn-social-dock summary::-webkit-details-marker{display:none}
.pn-social-dock-panel{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-bottom:9px;padding:10px;border:1px solid rgba(216,182,106,.28);border-radius:17px;background:rgba(7,12,8,.96);backdrop-filter:blur(18px);box-shadow:0 18px 48px rgba(0,0,0,.48)}
.pn-social-dock-panel a{display:block;padding:10px 9px;border:1px solid rgba(54,214,160,.18);border-radius:11px;background:linear-gradient(120deg,rgba(54,214,160,.07),rgba(216,182,106,.06));color:#f6f2e7!important;text-decoration:none!important;text-align:center;font-size:10px;font-weight:800}
.pn-social-dock-panel a:hover{border-color:rgba(216,182,106,.58);background:rgba(216,182,106,.12)}
@keyframes pnPremiumAurora{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
@keyframes pnPremiumText{to{background-position:220% 0}}
@keyframes pnPremiumSweep{from{background-position:220% 0}to{background-position:-220% 0}}
@media(max-width:900px){.pn-social-dock{right:12px;bottom:calc(76px + env(safe-area-inset-bottom))}}
@media(max-width:420px){.pn-social-dock-panel{grid-template-columns:1fr 1fr}.pn-social-dock summary{padding:11px 13px;font-size:11px}}
@media(prefers-reduced-motion:reduce){.hero,#pompnet-super-jinx-banner,.brand-name,.brand-sub,.brand-title,.logo-text,.brand-name:after{animation:none!important;transition:none!important}}
/* POMP NET MOHAMMAD — PALETTE V3: animated headings and stronger production selectors */
:root{--pn-obsidian:#060907;--pn-emerald:#36d6a0;--pn-gold:#d8b66a;--pn-violet:#a78bfa;--pn-red:#ff465c;--pn-text:#f6f2e7;--pn-line:rgba(216,182,106,.30)}
body{background-color:#060907!important;color:#f6f2e7!important}
body .card,body .panel,body .section,body .stat,body .box,body .modal,body .table-wrap,body .top,body .hero,body .user-card,body .server-card,body .settings-card,body .form-card{border-color:rgba(216,182,106,.30)!important;background-color:rgba(13,19,14,.94)!important;box-shadow:0 18px 52px rgba(0,0,0,.34),inset 0 1px rgba(255,255,255,.045)!important}
h1,h2,h3,.title,.section-title,.page-title{background:linear-gradient(105deg,#f3e2b4 0%,#36d6a0 34%,#a78bfa 66%,#ff7182 86%,#f3e2b4 100%)!important;background-size:240% 100%!important;-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent!important;color:transparent!important;text-shadow:none!important;animation:pnPompHeadingFlow 8s linear infinite!important}
.brand-name,.brand-sub,.brand-title,.logo-text,.pompnet-title-brand{background:linear-gradient(100deg,#f3e2b4 0%,#36d6a0 36%,#a78bfa 68%,#ff7182 88%,#f3e2b4 100%)!important;background-size:240% 100%!important;-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent!important;color:transparent!important;animation:pnPompHeadingFlow 8s linear infinite!important;text-shadow:none!important}
body .btn:not(.danger):not(.btn-danger):not(.btn-d),body button.btn:not(.danger):not(.btn-danger):not(.btn-d),body a.btn:not(.danger):not(.btn-danger):not(.btn-d),body .btn.primary,body button.primary,body #loginBox button[type=submit],body #setupBox button{border:1px solid rgba(216,182,106,.52)!important;background:linear-gradient(108deg,#15996b 0%,#d8b66a 56%,#9272dc 100%)!important;color:#07110b!important;font-weight:900!important;box-shadow:0 10px 28px rgba(54,214,160,.18),0 0 18px rgba(216,182,106,.10)!important}
body .btn.secondary,body button.secondary,body .btn.danger,body .btn.btn-danger,body .btn.btn-d{background:rgba(255,255,255,.045)!important;color:#f6f2e7!important;border:1px solid rgba(216,182,106,.25)!important}
body input,body select,body textarea{background:rgba(4,8,5,.88)!important;color:#f6f2e7!important;border-color:rgba(54,214,160,.30)!important}
body input:focus,body select:focus,body textarea:focus{border-color:rgba(216,182,106,.72)!important;box-shadow:0 0 0 3px rgba(216,182,106,.12),0 0 22px rgba(54,214,160,.10)!important}
body .sidebar,body .mob-bar{background:rgba(6,9,7,.98)!important;border-color:rgba(216,182,106,.22)!important}
body .sidebar .nav-item:hover,body .sidebar .nav-item.active,body .sidebar .nav-item.on{background:linear-gradient(100deg,rgba(54,214,160,.15),rgba(216,182,106,.11),rgba(167,139,250,.10))!important;color:#f3e2b4!important}
body a:not(.btn):not(.pn-social-dock a){color:#e6c77e!important}
body a:not(.btn):not(.pn-social-dock a):hover{color:#65e8b6!important}
body th{color:#e8d39e!important;border-color:rgba(216,182,106,.25)!important}
body td{border-color:rgba(216,182,106,.15)!important}
@keyframes pnPompHeadingFlow{to{background-position:240% 0}}
@media(prefers-reduced-motion:reduce){h1,h2,h3,.title,.section-title,.page-title,.brand-name,.brand-sub,.brand-title,.logo-text,.pompnet-title-brand{animation:none!important;background-position:50% 0!important}}
</style>"""
DOCK=r"""<details class="pn-social-dock" data-pn-social-dock="v1">
<summary>✦ ارتباط و اطلاعیه‌های POMP NET</summary><div class="pn-social-dock-panel">
<a href="https://t.me/pompnet" target="_blank" rel="noopener noreferrer">📢 کانال اطلاعیه‌ها</a>
<a href="https://t.me/PompNett" target="_blank" rel="noopener noreferrer">👥 گروه تلگرام</a>
<a href="https://t.me/Myporoxy18" target="_blank" rel="noopener noreferrer">🛰️ کانال پروکسی</a>
<a href="https://chat.whatsapp.com/Fj15hGxZPjc4mvMdE3Fkbn?s=cl&p=a&iam=2" target="_blank" rel="noopener noreferrer">🟢 گروه واتساپ</a>
<a href="https://www.instagram.com/mohammad_panel_pomp_net?knvt=MW9sZTNyNHMxcGQ3ag==" target="_blank" rel="noopener noreferrer">📸 اینستاگرام</a>
<a href="https://youtube.com/@pompnetmohammad_m?si=M0M4RXEhIkfuOTfI" target="_blank" rel="noopener noreferrer">▶️ یوتیوب</a>
<a href="https://t.me/NovaTunneli" target="_blank" rel="noopener noreferrer">🛟 پشتیبانی</a></div></details>"""
def atomic_write(path,data):
    fd,tmp=tempfile.mkstemp(prefix="pompnet-premium-",dir=str(path.parent))
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            f.write(data);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def main():
    if not MAIN.is_file():raise SystemExit("SAFE STOP: /app/main.py not found")
    source=MAIN.read_text(encoding="utf-8")
    for page in reversed(PAGES):
        pat=re.compile(r"(?m)^"+re.escape(page)+r"\s*=\s*r?(\x22{3}|\x27{3})")
        matches=list(pat.finditer(source))
        if len(matches)!=1:raise SystemExit("SAFE STOP: expected one "+page)
        m=matches[0];q=m.group(1);start=m.end();end=source.find(q,start)
        if end<0:raise SystemExit("SAFE STOP: closing quote missing for "+page)
        html=source[start:end]
        if html.count("</head>")!=1 or html.count("</body>")!=1:raise SystemExit("SAFE STOP: unexpected HTML boundaries in "+page)
        if STYLE_MARKER not in html:html=html.replace("</head>",STYLE+"\n</head>",1)
        if page!="LANDING_HTML" and DOCK_MARKER not in html:html=html.replace("</body>",DOCK+"\n</body>",1)
        source=source[:start]+html+source[end:]
    with tempfile.TemporaryDirectory(prefix="pompnet-premium-check-") as folder:
        candidate=Path(folder)/"main.py";candidate.write_text(source,encoding="utf-8");py_compile.compile(str(candidate),doraise=True)
    atomic_write(MAIN,source)
    saved=MAIN.read_text(encoding="utf-8")
    required=("pompnet-premium-theme-v3","https://t.me/pompnet","https://t.me/PompNett","https://t.me/Myporoxy18","https://chat.whatsapp.com/Fj15hGxZPjc4mvMdE3Fkbn","https://www.instagram.com/mohammad_panel_pomp_net","https://youtube.com/@pompnetmohammad_m","https://t.me/NovaTunneli")
    for page in PAGES:
        pat=re.compile(r"(?m)^"+re.escape(page)+r"\s*=\s*r?(\x22{3}|\x27{3})");m=pat.search(saved);q=m.group(1);start=m.end();end=saved.find(q,start);html=saved[start:end]
        if STYLE_MARKER not in html:raise SystemExit("POST-WRITE: theme missing in "+page)
        if page=="LANDING_HTML" and "POMP NET MOHAMMAD OFFICIAL SOCIAL LINKS" not in html:raise SystemExit("POST-WRITE: landing social section missing")
        if page!="LANDING_HTML" and DOCK_MARKER not in html:raise SystemExit("POST-WRITE: social dock missing in "+page)
        if any(link not in html for link in required[1:]):raise SystemExit("POST-WRITE: official social link missing in "+page)
    py_compile.compile(str(MAIN),doraise=True)
    print("POMP NET PREMIUM THEME: OK; ALL FOUR HTML PAGES; SOCIAL LINKS; PYTHON SYNTAX")
if __name__=="__main__":main()
