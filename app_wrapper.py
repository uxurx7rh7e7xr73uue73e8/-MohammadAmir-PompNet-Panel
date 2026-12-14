import html
import hmac
import os

from fastapi import Header, HTTPException
from fastapi.responses import HTMLResponse
from main import app
import main as panel

from pompnet_security import install_security


# ============================================================
# POMP NET SECURITY
# ============================================================

# امنیت روی همان اپ اصلی اعمال می‌شود؛ مسیرها و APIهای اصلی دست‌نخورده‌اند.
install_security(app)


# ============================================================
# RAILWAY HEALTH CHECK
# ============================================================

@app.get("/health")
async def health_check():
    """مسیر عمومی سلامت Railway؛ بدون نیاز به Login یا Xray."""

    return {
        "ok": True,
        "service": "🚀 POMP NET MOHAMMAD",
        "status": "healthy",
    }


# ============================================================
# READ-ONLY POMP NET DASHBOARD PREVIEW
# ============================================================

@app.get("/pompnet-preview", response_class=HTMLResponse)
async def pompnet_dashboard_preview():
    """
    پیش‌نمایش فقط‌خواندنی است.
    فقط آمار تجمیعی را نشان می‌دهد و هیچ شناسه، لینک اشتراک،
    اطلاعات شخصی یا عملیات مدیریتی را افشا/اجرا نمی‌کند.
    """

    links = getattr(panel, "LINKS", {})
    if not isinstance(links, dict):
        links = {}

    active_count = 0
    used_total = 0
    protocols = set()
    ports = set()

    for item in links.values():
        if not isinstance(item, dict):
            continue

        try:
            if panel.is_link_allowed(item):
                active_count += 1
        except Exception:
            pass

        try:
            used_total += max(0, int(item.get("used_bytes", 0) or 0))
        except (TypeError, ValueError):
            pass

        protocol = str(item.get("protocol") or "نامشخص").strip()
        if protocol:
            protocols.add(protocol)

        try:
            port = int(item.get("port", 0) or 0)
            if 1 <= port <= 65535:
                ports.add(port)
        except (TypeError, ValueError):
            pass

    total_count = len(links)
    connections_count = len(getattr(panel, "connections", {}) or {})
    app_port = int(os.getenv("PORT", getattr(panel, "PORT", 8080)) or 8080)

    try:
        traffic_text = panel.fmt_bytes(used_total)
    except Exception:
        traffic_text = f"{used_total} B"

    protocol_html = "".join(
        f'<span class="pill">{html.escape(value)}</span>'
        for value in sorted(protocols)
    ) or '<span class="muted">هنوز پروتکلی ثبت نشده است</span>'

    port_html = "".join(
        f'<span class="pill port">{port}</span>'
        for port in sorted(ports)
    ) or '<span class="muted">هنوز پورتی ثبت نشده است</span>'

    page = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#050509">
<meta name="robots" content="noindex,nofollow">
<title>🚀 POMP NET MOHAMMAD | Dashboard Preview</title>
<style>
:root{{--bg:#050509;--card:#11101a;--line:rgba(139,53,255,.24);--text:#f6f3ff;--muted:#a59ab9;--purple:#8b35ff;--blue:#168cff;}}
*{{box-sizing:border-box}}
body{{margin:0;min-height:100vh;background:radial-gradient(900px 450px at 90% -10%,rgba(139,53,255,.22),transparent 65%),radial-gradient(700px 420px at 0% 30%,rgba(22,140,255,.13),transparent 65%),var(--bg);color:var(--text);font-family:Tahoma,Vazirmatn,system-ui,sans-serif}}
.wrap{{width:min(1120px,calc(100% - 28px));margin:auto;padding:28px 0 55px}}
header{{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-bottom:24px}}
.brand{{display:flex;align-items:center;gap:12px}}
.logo{{width:48px;height:48px;border-radius:15px;display:grid;place-items:center;background:linear-gradient(145deg,#8b35ff,#168cff);font-weight:1000;font-size:18px;box-shadow:0 0 28px rgba(139,53,255,.32)}}
h1{{font-size:clamp(18px,4vw,25px);margin:0;font-weight:950}}
.sub{{font-size:11px;color:var(--muted);margin-top:5px}}
.badge{{border:1px solid rgba(139,53,255,.4);background:rgba(139,53,255,.12);color:#d7baff;padding:8px 12px;border-radius:999px;font-size:11px;font-weight:800;white-space:nowrap}}
.hero{{padding:22px;border:1px solid var(--line);border-radius:24px;background:linear-gradient(135deg,rgba(139,53,255,.16),rgba(22,140,255,.07)),rgba(15,13,23,.9);box-shadow:0 20px 60px rgba(0,0,0,.3)}}
.hero h2{{margin:0 0 8px;font-size:20px}}
.hero p{{margin:0;color:var(--muted);font-size:13px;line-height:2}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px;margin-top:15px}}
.card{{padding:18px;border:1px solid var(--line);border-radius:19px;background:linear-gradient(145deg,rgba(255,255,255,.045),rgba(255,255,255,.01)),var(--card);min-width:0}}
.label{{font-size:11px;color:var(--muted)}}
.value{{font-size:clamp(20px,4vw,29px);font-weight:950;margin-top:9px;overflow-wrap:anywhere}}
.section{{margin-top:15px;padding:20px;border:1px solid var(--line);border-radius:20px;background:rgba(17,16,26,.9)}}
.section h3{{margin:0 0 14px;font-size:14px}}
.pills{{display:flex;flex-wrap:wrap;gap:8px}}
.pill{{padding:8px 12px;border:1px solid rgba(139,53,255,.28);border-radius:12px;background:rgba(139,53,255,.1);font-size:11px;direction:ltr}}
.pill.port{{border-color:rgba(22,140,255,.28);background:rgba(22,140,255,.1)}}
.muted{{color:var(--muted);font-size:12px}}
.actions{{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}}
.social-grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}
.pn-social-link{{display:flex;align-items:center;justify-content:space-between;gap:10px;min-width:0;padding:13px 15px;border:1px solid rgba(98,245,208,.2);border-radius:14px;background:linear-gradient(115deg,rgba(98,245,208,.08),rgba(183,140,255,.07));color:#f6f3ff;text-decoration:none;font-size:12px;font-weight:800;transition:transform .18s ease,border-color .18s ease}}
.pn-social-link:hover{{transform:translateY(-2px);border-color:rgba(215,255,95,.5)}}
.pn-social-link b{{color:#D7FF5F;font-size:17px}}
@media(max-width:480px){{.social-grid{{grid-template-columns:1fr}}}}

a.btn{{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;padding:12px 17px;border-radius:13px;background:linear-gradient(100deg,#8b35ff,#168cff);color:white;font-size:12px;font-weight:900}}
a.btn.secondary{{background:rgba(255,255,255,.06);border:1px solid var(--line)}}
.note{{margin-top:16px;padding:13px 15px;border-radius:14px;background:rgba(22,140,255,.07);border:1px solid rgba(22,140,255,.18);font-size:11px;line-height:2;color:#c7dfff}}
footer{{text-align:center;color:#776c8c;font-size:10px;margin-top:22px}}

/* POMP NET MOHAMMAD — Obsidian / Emerald / Champagne / Violet */
:root{{--bg:#060907;--card:#101711;--line:rgba(220,194,122,.25);--text:#f6f2e7;--muted:#a9aa9f;--purple:#a78bfa;--blue:#36d6a0}}
body{{background:radial-gradient(850px 460px at 88% -8%,rgba(220,194,122,.14),transparent 62%),radial-gradient(720px 440px at 4% 24%,rgba(54,214,160,.13),transparent 64%),radial-gradient(640px 420px at 52% 110%,rgba(167,139,250,.13),transparent 65%),#060907!important;color:#f6f2e7!important}}
header{{border-color:rgba(220,194,122,.22);background:rgba(10,15,11,.84);box-shadow:0 18px 48px rgba(0,0,0,.32),inset 0 1px rgba(255,255,255,.05)}}
.logo{{background:linear-gradient(135deg,#36d6a0,#d8b66a 58%,#a78bfa)!important;color:#07110b!important;box-shadow:0 0 30px rgba(54,214,160,.22)}}
.hero,.section,.card{{border-color:rgba(220,194,122,.22)!important;background:linear-gradient(145deg,rgba(18,28,20,.96),rgba(8,12,10,.97))!important;box-shadow:0 18px 52px rgba(0,0,0,.34),inset 0 1px rgba(255,255,255,.04)}}
.hero{{background:radial-gradient(ellipse at 92% 0%,rgba(220,194,122,.15),transparent 48%),linear-gradient(135deg,rgba(18,31,22,.98),rgba(8,12,10,.98))!important}}
h1,h2,h3,.value{{color:#f6f2e7!important;text-shadow:0 0 18px rgba(220,194,122,.10)}}
.badge,.pill{{border-color:rgba(54,214,160,.28)!important;background:rgba(54,214,160,.08)!important;color:#b9f4d8!important}}
.pill.port{{border-color:rgba(220,194,122,.28)!important;background:rgba(220,194,122,.08)!important;color:#f1dba4!important}}
a.btn{{background:linear-gradient(110deg,#15996b,#d8b66a 58%,#9272dc)!important;color:#07110b!important;box-shadow:0 10px 28px rgba(54,214,160,.16)}}
a.btn.secondary{{background:rgba(255,255,255,.045)!important;border-color:rgba(220,194,122,.25)!important;color:#f6f2e7!important}}
.note{{background:rgba(54,214,160,.06)!important;border-color:rgba(54,214,160,.2)!important;color:#c5e9d5!important}}
.pn-social-link{{border-color:rgba(220,194,122,.24)!important;background:linear-gradient(110deg,rgba(54,214,160,.09),rgba(220,194,122,.08),rgba(167,139,250,.08))!important}}
.pn-social-link b{{color:#e6c77e!important}}
.brand,.logo,.badge{{animation:pnPreviewGlow 5s ease-in-out infinite}}
@keyframes pnPreviewGlow{{0%,100%{{filter:brightness(.96)}}50%{{filter:brightness(1.13)}}}}
@media(prefers-reduced-motion:reduce){{.brand,.logo,.badge{{animation:none!important}}}}

@media(max-width:700px){{.wrap{{padding-top:17px}}header{{align-items:flex-start;flex-direction:column}}.grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}}.card{{padding:14px}}.hero{{padding:18px}}}}
@media(max-width:390px){{.grid{{grid-template-columns:1fr 1fr}}.badge{{font-size:10px}}}}

/* POMP NET MOHAMMAD premium dashboard polish — presentation only */
:root{{color-scheme:dark}}
body{{background-image:radial-gradient(900px 520px at 88% -8%,rgba(139,53,255,.25),transparent 62%),radial-gradient(680px 440px at 4% 24%,rgba(22,140,255,.16),transparent 66%),linear-gradient(180deg,#050509 0%,#090711 58%,#050509 100%)}}
.wrap{{max-width:1180px;padding-top:34px}}
header{{padding:14px 17px;border:1px solid rgba(139,53,255,.22);border-radius:20px;background:rgba(10,9,17,.82);box-shadow:0 14px 48px rgba(0,0,0,.28);backdrop-filter:blur(14px)}}
.logo{{position:relative;border:1px solid rgba(255,255,255,.22);background:linear-gradient(145deg,#8b35ff 0%,#5120a8 55%,#168cff 100%);box-shadow:0 0 0 5px rgba(139,53,255,.07),0 12px 32px rgba(139,53,255,.28)}}
.logo:after{{content:"";position:absolute;inset:-5px;border:1px solid rgba(139,53,255,.22);border-radius:19px}}
.hero{{position:relative;overflow:hidden;padding:clamp(22px,4vw,34px);background:radial-gradient(440px 210px at 100% 0%,rgba(139,53,255,.22),transparent 70%),linear-gradient(125deg,rgba(23,14,40,.97),rgba(8,12,25,.97));border-color:rgba(166,112,255,.32);box-shadow:0 24px 72px rgba(0,0,0,.38),inset 0 1px rgba(255,255,255,.05)}}
.hero:after{{content:"POMP NET MOHAMMAD";position:absolute;left:22px;bottom:8px;font:900 38px/1 system-ui;letter-spacing:5px;color:rgba(255,255,255,.025);pointer-events:none}}
.hero h2{{font-size:clamp(21px,4vw,29px);letter-spacing:-.5px}}
.grid{{gap:15px}}
.card{{position:relative;overflow:hidden;border-color:rgba(139,53,255,.22);background:linear-gradient(145deg,rgba(24,17,39,.96),rgba(10,10,18,.98));box-shadow:0 15px 38px rgba(0,0,0,.24),inset 0 1px rgba(255,255,255,.035);transition:transform .2s ease,border-color .2s ease}}
.card:before{{content:"";position:absolute;inset:0 0 auto;height:2px;background:linear-gradient(90deg,transparent,#8b35ff,#168cff,transparent);opacity:.72}}
.card:hover{{transform:translateY(-3px);border-color:rgba(139,53,255,.48)}}
.value{{font-variant-numeric:tabular-nums;letter-spacing:-.7px}}
.section{{border-color:rgba(139,53,255,.2);background:linear-gradient(145deg,rgba(19,14,31,.96),rgba(8,9,16,.96));box-shadow:0 14px 36px rgba(0,0,0,.2)}}
.pill{{border-radius:999px;background:rgba(139,53,255,.13);color:#e8d9ff}}
.pill.port{{color:#cbe5ff}}
a.btn{{box-shadow:0 9px 26px rgba(139,53,255,.23);transition:transform .18s ease,filter .18s ease}}
a.btn:hover{{transform:translateY(-2px);filter:brightness(1.12)}}
a.btn.secondary{{background:rgba(255,255,255,.045);box-shadow:none}}
.note{{border-color:rgba(22,140,255,.24);background:linear-gradient(110deg,rgba(22,140,255,.09),rgba(139,53,255,.06))}}
footer{{padding-top:16px;border-top:1px solid rgba(139,53,255,.13);letter-spacing:.3px}}
@media(max-width:700px){{.wrap{{padding-top:14px}}.grid{{gap:10px}}header{{padding:12px;border-radius:16px}}.hero:after{{font-size:27px}}}}
@media(prefers-reduced-motion:reduce){{*,*:before,*:after{{transition:none!important;scroll-behavior:auto!important}}}}


/* POMP NET MOHAMMAD COLOR SYSTEM V3 — preview mirrors the production panel */
:root{{--pn-bg:#060907;--pn-emerald:#36d6a0;--pn-gold:#d8b66a;--pn-violet:#a78bfa;--pn-red:#ff465c;--pn-text:#f6f2e7;--pn-muted:#aaa99e;--pn-line:rgba(216,182,106,.30)}}
html,body{{background-color:#060907!important;color:#f6f2e7!important}}
body{{background-image:radial-gradient(920px 520px at 88% -8%,rgba(216,182,106,.16),transparent 62%),radial-gradient(740px 470px at 4% 24%,rgba(54,214,160,.15),transparent 64%),radial-gradient(680px 430px at 55% 110%,rgba(167,139,250,.15),transparent 66%),linear-gradient(160deg,#060907,#090e0a 58%,#060907)!important}}
h1,h2,h3,.hero h2,.section h3{{background:linear-gradient(105deg,#f3e2b4 0%,#36d6a0 34%,#a78bfa 70%,#f3e2b4 100%)!important;background-size:240% 100%!important;-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent!important;color:transparent!important;text-shadow:none!important;animation:pnPompHeadingFlow 8s linear infinite!important}}
.hero,.section,.card{{border-color:rgba(216,182,106,.30)!important;background:linear-gradient(145deg,rgba(18,28,20,.96),rgba(8,12,10,.97))!important;box-shadow:0 18px 52px rgba(0,0,0,.34),inset 0 1px rgba(255,255,255,.04)!important}}
.logo{{background:linear-gradient(135deg,#36d6a0,#d8b66a 58%,#a78bfa)!important;color:#07110b!important;box-shadow:0 0 30px rgba(54,214,160,.22)!important}}
.badge,.pill{{border-color:rgba(54,214,160,.34)!important;background:rgba(54,214,160,.09)!important;color:#baf3d9!important}}
a.btn{{background:linear-gradient(110deg,#15996b,#d8b66a 58%,#9272dc)!important;color:#07110b!important;box-shadow:0 10px 28px rgba(54,214,160,.18)!important}}
a.btn.secondary{{background:rgba(255,255,255,.045)!important;border-color:var(--pn-line)!important;color:#f6f2e7!important}}
.pn-social-link{{border-color:rgba(216,182,106,.28)!important;background:linear-gradient(110deg,rgba(54,214,160,.09),rgba(216,182,106,.08),rgba(167,139,250,.08))!important;color:#f6f2e7!important}}
.pn-social-link b{{color:#d8b66a!important}}
.value{{color:#f6f2e7!important}}
@keyframes pnPompHeadingFlow{{to{{background-position:240% 0}}}}
@media(prefers-reduced-motion:reduce){{h1,h2,h3,.hero h2,.section h3{{animation:none!important;background-position:50% 0!important}}}}

</style>
</head>
<body>
<main class="wrap">
<header>
  <div class="brand"><div class="logo">PM</div><div><h1>POMP NET MOHAMMAD</h1><div class="sub">💙━━━━━━━━━━━━━━━━━━💙<br>🚀 POMP NET MOHAMMAD · پنل مدیریت و اشتراک</div></div></div>
  <div class="badge">نمایش اطلاعات · READ ONLY</div>
</header>
<section class="hero">
  <h2>داشبورد اختصاصی POMP NET MOHAMMAD</h2>
  <p>این صفحه فقط آمار تجمیعی پردازش فعلی پنل را نمایش می‌دهد. ساخت، حذف، ویرایش کاربر یا تغییر تنظیمات از این صفحه انجام نمی‌شود و داشبورد اصلی دست‌نخورده باقی می‌ماند.</p>
  <div class="actions"><a class="btn" href="/dashboard">ورود به داشبورد اصلی</a><a class="btn secondary" href="/health">بررسی سلامت سرویس</a></div>
</section>
<section class="section" aria-label="راه‌های ارتباطی POMP NET">
  <h3>📣 اطلاعیه‌ها و شبکه‌های رسمی POMP NET</h3>
  <div class="social-grid">
<a class="pn-social-link" href="https://t.me/pompnet" target="_blank" rel="noopener noreferrer"><span>📢 کانال اخبار و اطلاعیه‌ها</span><b>↗</b></a>
<a class="pn-social-link" href="https://t.me/PompNett" target="_blank" rel="noopener noreferrer"><span>👥 گروه تلگرام</span><b>↗</b></a>
<a class="pn-social-link" href="https://t.me/Myporoxy18" target="_blank" rel="noopener noreferrer"><span>🛰️ کانال پروکسی</span><b>↗</b></a>
<a class="pn-social-link" href="https://chat.whatsapp.com/Fj15hGxZPjc4mvMdE3Fkbn?s=cl&p=a&iam=2" target="_blank" rel="noopener noreferrer"><span>🟢 گروه واتساپ</span><b>↗</b></a>
<a class="pn-social-link" href="https://www.instagram.com/mohammad_panel_pomp_net?knvt=MW9sZTNyNHMxcGQ3ag==" target="_blank" rel="noopener noreferrer"><span>📸 اینستاگرام</span><b>↗</b></a>
<a class="pn-social-link" href="https://youtube.com/@pompnetmohammad_m?si=M0M4RXEhIkfuOTfI" target="_blank" rel="noopener noreferrer"><span>▶️ یوتیوب</span><b>↗</b></a>
<a class="pn-social-link" href="https://t.me/NovaTunneli" target="_blank" rel="noopener noreferrer"><span>🛟 پشتیبانی تلگرام</span><b>↗</b></a>
  </div>
  <div class="muted" style="margin-top:12px">برای خبرها و اطلاعیه‌های رسمی، کانال تلگرام را دنبال کنید.</div>
</section>
<section class="grid">
  <div class="card"><div class="label">کل کانفیگ‌ها</div><div class="value">{total_count}</div></div>
  <div class="card"><div class="label">کانفیگ‌های فعال</div><div class="value">{active_count}</div></div>
  <div class="card"><div class="label">ترافیک ثبت‌شده</div><div class="value">{html.escape(str(traffic_text))}</div></div>
  <div class="card"><div class="label">اتصال‌های جاری</div><div class="value">{connections_count}</div></div>
  <div class="card"><div class="label">پورت داخلی Railway</div><div class="value" dir="ltr">{app_port}</div></div>
  <div class="card"><div class="label">تعداد پروتکل‌ها</div><div class="value">{len(protocols)}</div></div>
</section>
<section class="section"><h3>پروتکل‌های ثبت‌شده</h3><div class="pills">{protocol_html}</div></section>
<section class="section"><h3>پورت‌های موجود در کانفیگ‌ها</h3><div class="pills">{port_html}</div></section>
<div class="note">نکته: این آمار از داده‌های موجود در حافظه‌ی پردازش خوانده می‌شود؛ این صفحه دیتابیس را تغییر نمی‌دهد و هیچ شناسه یا لینک خصوصی اشتراک را نمایش نمی‌دهد.</div>
<footer>🚀 POMP NET MOHAMMAD · قدرت ساخت، آزادی انتخاب، کنترل در دستان تو</footer>
</main>
</body>
</html>"""

    return HTMLResponse(
        page,
        headers={"Cache-Control": "no-store"},
    )


# ============================================================
# POMP NET STATUS TOKEN
# ============================================================

def status_token_ok(token: str | None):
    expected = os.getenv(
        "POMPNET_STATUS_TOKEN",
        "",
    ).strip()

    if not expected or not token:
        return False

    return hmac.compare_digest(token, expected)


# ============================================================
# POMP NET XRAY STATUS
# ============================================================

@app.get("/api/pompnet/xray")
async def pompnet_xray_status(
    x_pompnet_token: str | None = Header(default=None),
):
    """وضعیت Xray؛ هیچ WebSocket جدیدی تعریف نمی‌شود."""

    if not status_token_ok(x_pompnet_token):
        raise HTTPException(status_code=404, detail="not found")

    from pompnet_xray import get_xray_status
    return get_xray_status()


# ============================================================
# POMP NET SECURITY STATUS
# ============================================================

@app.get("/api/pompnet/security")
async def pompnet_security_status():
    return {
        "security": "enabled",
        "websocket_proxy": "ahb-core",
        "xray_public_port": False,
        "status_endpoint_protected": True,
    }
