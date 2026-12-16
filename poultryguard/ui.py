"""Bespoke UI theming for PoultryGuard — light/dark themes, RTL (Arabic) support,
and a translated header. Hides the default Streamlit chrome so the app does not
read as a stock Streamlit template.
"""
from __future__ import annotations
import streamlit as st

# ------------------------------------------------------------------ base CSS
_BASE = """
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Inter:wght@400;500;600&family=Cairo:wght@400;600;700&display=swap');

:root{
  --brand:#1f9d61; --brand-2:#13784a; --brand-ink:#0c3d27;
  --ink:#15241c; --muted:#5f7067; --line:#e2e7e1;
  --bg:#eef1ec; --card:#ffffff; --accent:#f59e0b; --danger:#e11d48; --ok:#1f9d61;
  --app-grad: radial-gradient(1200px 400px at 80% -10%, #dff0e6 0%, rgba(223,240,230,0) 60%);
}

#MainMenu, footer{display:none !important;}
/* the header stays, see-through: it holds the button that reopens the sidebar */
header[data-testid="stHeader"]{background:transparent !important; pointer-events:none;}
[data-testid="stToolbarActions"], [data-testid="stMainMenu"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"]{display:none !important;}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"]{pointer-events:auto;
  background:var(--brand-2) !important; border-radius:10px; box-shadow:0 4px 12px -4px rgba(0,0,0,.4);}
[data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapsedControl"] *{color:#fff !important;}
.stDeployButton, [data-testid="stAppDeployButton"]{display:none !important;}

html, body, [class*="css"], .stApp{font-family:'Inter',system-ui,sans-serif; color:var(--ink);}
.stApp{background:var(--app-grad), var(--bg);}
h1,h2,h3,h4{font-family:'Sora','Inter',sans-serif; letter-spacing:-.01em; color:var(--ink);}
.block-container{padding-top:1.0rem; padding-bottom:3rem; max-width:1340px;}

.pg-header{display:flex; align-items:center; gap:.9rem;
  background:linear-gradient(100deg,var(--brand-2) 0%, var(--brand) 55%, #27b473 100%);
  color:#fff; padding:16px 22px; border-radius:16px; margin-bottom:14px;
  box-shadow:0 10px 30px -12px rgba(19,120,74,.55);}
.pg-badge{font-size:26px; line-height:1; background:rgba(255,255,255,.16);
  width:46px; height:46px; display:flex; align-items:center; justify-content:center; border-radius:12px;}
.pg-title{font-family:'Sora',sans-serif; font-weight:700; font-size:1.28rem; margin:0; color:#fff;}
.pg-sub{font-size:.82rem; opacity:.9; margin:0; color:#fff;}
.pg-spacer{flex:1}
.pg-pill{background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.28);
  padding:5px 12px; border-radius:999px; font-size:.76rem; font-weight:600;}

[data-testid="stSidebar"]{background:linear-gradient(180deg,#0f2e20 0%, #123a28 100%); border-right:1px solid #0b241a;}
[data-testid="stSidebar"] *{color:#e8f2ec !important;}
[data-testid="stSidebar"] label{color:#bcd6c8 !important; font-weight:500;}
/* inputs in the (dark) sidebar keep a light field + dark text so values are readable */
[data-testid="stSidebar"] input, [data-testid="stSidebar"] textarea,
[data-testid="stSidebar"] [data-baseweb="input"] input,
[data-testid="stSidebar"] [data-baseweb="select"] div[role="button"]{color:#15241c !important;}
[data-testid="stSidebar"] input::placeholder{color:#6b7a72 !important;}
[data-testid="stSidebar"] [data-testid="stExpander"]{border:1px solid rgba(255,255,255,.08);
  border-radius:12px; background:rgba(255,255,255,.03);}
[data-testid="stSidebar"] hr{border-color:rgba(255,255,255,.12);}
/* keep section headings dark behind the light text, including when open/focused */
[data-testid="stSidebar"] [data-testid="stExpander"] summary{background:transparent !important;}
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover{background:rgba(255,255,255,.08) !important;}

.stTabs [data-baseweb="tab-list"]{gap:6px; background:var(--card); padding:6px;
  border-radius:14px; border:1px solid var(--line); box-shadow:0 1px 2px rgba(0,0,0,.03); flex-wrap:wrap;}
.stTabs [data-baseweb="tab"]{height:40px; border-radius:10px; padding:0 14px; font-weight:600; color:var(--muted); background:transparent;}
.stTabs [aria-selected="true"]{background:linear-gradient(100deg,var(--brand-2),var(--brand)) !important; color:#fff !important;}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"]{display:none;}

[data-testid="stMetric"]{background:var(--card); border:1px solid var(--line);
  padding:14px 16px; border-radius:14px; box-shadow:0 1px 2px rgba(0,0,0,.04);}
[data-testid="stMetricValue"]{font-family:'Sora',sans-serif; color:var(--brand-2);}
[data-testid="stMetricLabel"]{color:var(--muted); font-weight:600;}
[data-testid="stDataFrame"]{border:1px solid var(--line); border-radius:12px; overflow:hidden;}

.stButton>button{border-radius:10px; font-weight:600; border:1px solid var(--line);
  transition:transform .05s ease, box-shadow .2s ease; background:var(--card); color:var(--ink);}
.stButton>button:hover{transform:translateY(-1px); box-shadow:0 6px 16px -8px rgba(0,0,0,.35);}
[data-testid="stSidebar"] .stButton>button{background:var(--brand); color:#fff !important; border:none;}
[data-testid="stSidebar"] .stButton>button:hover{background:#25b06f;}

/* primary button (Sign in): white on green in every state and theme */
.stApp .stButton>button[kind="primary"],
.stApp .stButton>button[data-testid="stBaseButton-primary"]{background:var(--brand-2) !important; border:none;}
.stApp .stButton>button[kind="primary"] *,
.stApp .stButton>button[data-testid="stBaseButton-primary"] *{color:#fff !important;}

.pg-card{background:var(--card); border:1px solid var(--line); border-radius:16px;
  padding:18px 20px; box-shadow:0 1px 2px rgba(0,0,0,.04);}
.pg-chip{display:inline-flex; align-items:center; gap:6px; padding:4px 10px; border-radius:999px; font-size:.75rem; font-weight:600;}
.pg-chip.ok{background:#e7f6ee; color:#13784a;} .pg-chip.warn{background:#fdf0dc; color:#b06a06;} .pg-chip.bad{background:#fde7ec; color:#b11236;}
.pg-caption{color:var(--muted); font-size:.85rem;}
.stAlert{border-radius:12px;}

/* login */
.pg-login{max-width:430px; margin:4vh auto 0; }
.pg-login .pg-card{padding:26px 28px;}
.pg-login-brand{display:flex; align-items:center; gap:12px; margin-bottom:6px;}
.pg-login-brand .pg-badge{background:var(--brand); color:#fff;}
.pg-demo{font-size:.78rem; color:var(--muted); background:rgba(31,157,97,.07);
  border:1px dashed rgba(31,157,97,.4); border-radius:10px; padding:8px 12px; margin-top:6px;}

/* ---- sign-in page: one centred, narrow column ---- */
.block-container:has(.pg-login-brand){max-width:480px; padding-top:7vh;}
.block-container:has(.pg-login-brand) .pg-login-brand{flex-direction:column; text-align:center; gap:10px; margin:0;}
.block-container:has(.pg-login-brand) .pg-login-brand .pg-badge{width:60px; height:60px; font-size:32px; border-radius:16px;}
.block-container:has(.pg-login-brand) .pg-title{font-size:1.5rem;}
.block-container:has(.pg-login-brand) h4{text-align:center; font-size:1.1rem; padding-top:.6rem;}
.block-container:has(.pg-login-brand) .stButton>button{min-height:46px; margin-top:4px;}
.pg-demo{line-height:1.8; padding:12px 16px;}

/* ---- dashboard cards and charts ---- */
[data-testid="stMetric"]{border-top:3px solid var(--brand); height:100%;}
[data-testid="stMetricValue"]{font-size:2rem;}
/* charts keep a white card in both themes so their axis text stays readable */
/* padding goes on the outer box so the chart sizes itself to fit inside */
[data-testid="stElementContainer"]:has([data-testid="stVegaLiteChart"]){box-sizing:border-box;
  background:#fff; border:1px solid var(--line); border-radius:14px; padding:14px 16px 8px;
  box-shadow:0 1px 2px rgba(0,0,0,.04);}

/* ---- layout polish and responsiveness ---- */
.pg-header{flex-wrap:wrap; row-gap:10px;}
.pg-header>div:nth-child(2){flex:1 1 240px; min-width:0;}
.pg-header .pg-spacer{display:none;}
.pg-header .pg-badge{flex:0 0 46px;}
.pg-pill{white-space:nowrap;}

/* tabs: one tidy row that scrolls sideways when space runs out */
.stTabs [data-baseweb="tab-list"], .stTabs [role="tablist"]{flex-wrap:nowrap !important; overflow-x:auto; scrollbar-width:thin;}
.stTabs [data-baseweb="tab"], .stTabs [role="tab"]{flex:0 0 auto; white-space:nowrap; padding:0 16px !important;}

/* sidebar: language and dark switch wrap instead of being cut off */
[data-testid="stSidebar"] [data-testid="stHorizontalBlock"]{flex-wrap:wrap; gap:.6rem;}
[data-testid="stSidebar"] [data-testid="stColumn"]{min-width:max-content !important; flex:1 1 auto !important;}
[data-testid="stSidebar"] [data-testid="stCheckbox"] *{white-space:nowrap; text-overflow:clip;}
/* switch track must stay visible on the dark sidebar */
[data-testid="stSidebar"] [data-testid="stCheckbox"] label>div:not(:has(p)):not([data-testid]){outline:1px solid rgba(255,255,255,.55); border-radius:999px;}
[data-testid="stSidebar"] hr{margin:.6rem 0;}

@media (max-width:640px){
  .block-container{padding-left:.8rem !important; padding-right:.8rem !important;}
  .pg-header{padding:12px 14px; border-radius:14px;}
  .pg-title{font-size:1.08rem;}
  .pg-pill{font-size:.7rem; padding:4px 9px;}
  h2, h3{font-size:1.25rem !important;}
}

/* tabs: a single rounded bar with evenly aligned pills */
.stTabs [role="tablist"]{background:var(--card); border:1px solid var(--line); border-radius:14px;
  padding:5px !important; gap:4px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,.04);}
.stTabs [data-testid="stTabHighlight"], .stTabs .react-aria-SelectionIndicator{display:none !important;}
.stTabs [role="tab"]{height:38px; margin:0 !important; border:0 !important; border-radius:10px;
  justify-content:center; color:var(--muted);}
.stTabs [role="tab"] p{font-weight:600; margin:0;}
.stTabs [role="tab"]:hover{background:rgba(31,157,97,.1);}
.stTabs [role="tab"][aria-selected="true"]{background:var(--brand-2) !important;}
.stTabs [role="tab"][aria-selected="true"] p{color:#fff !important;}

/* demo accounts: click to fill the sign-in boxes */
.pg-demo-title{font-size:.8rem; font-weight:700; color:var(--muted); margin-top:6px;}
[class*="st-key-demo_"] button{justify-content:flex-start; font-weight:500; min-height:40px !important;
  border:1px dashed rgba(31,157,97,.5) !important;}
[class*="st-key-demo_"] button p{font-size:.82rem;}

/* no empty gaps from helper elements */
[data-testid="stElementContainer"]:has(style){display:none;}

@media (max-width:640px){
  .block-container{padding-top:3.4rem !important;}
  .block-container:has(.pg-login-brand){padding-top:1rem !important;}
}

/* ================= redesign ================= */
/* sign-in: one white card on a soft wave backdrop */
.stApp:has(.pg-login-brand){background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 120' preserveAspectRatio='none'%3E%3Cpath d='M0 60 C80 10 160 100 260 60 S370 30 400 45 V120 H0Z' fill='%231f9d61' fill-opacity='.18'/%3E%3Cpath d='M0 90 C90 50 180 120 280 85 S370 70 400 80 V120 H0Z' fill='%231f9d61' fill-opacity='.28'/%3E%3C/svg%3E") bottom/100% 220px no-repeat fixed, var(--app-grad), var(--bg);}
.block-container:has(.pg-login-brand){max-width:440px; background:var(--card); border:1px solid var(--line);
  border-radius:24px; padding:26px 32px 30px !important; margin:4vh auto;
  box-shadow:0 24px 60px -30px rgba(12,61,39,.35);}
.pg-login-brand{display:flex; flex-direction:column; align-items:center; text-align:center; gap:8px;}
.pg-login-name{font-family:'Sora',sans-serif; font-weight:700; font-size:1.55rem; color:var(--ink);}
.pg-demo-title{display:flex; align-items:center; gap:10px; justify-content:center; font-weight:600;}
.pg-demo-title::before, .pg-demo-title::after{content:""; flex:1; height:1px; background:var(--line);}
[class*="st-key-demo_"]{margin-top:-14px;}
[class*="st-key-demo_"] button>div, [class*="st-key-demo_"] button>div>span{justify-content:flex-start !important; width:100%;}
.stApp [class*="st-key-demo_"] button{border:0 !important; background:transparent !important;
  box-shadow:none; min-height:30px !important; padding:2px 8px; margin-top:0;}
.stApp [class*="st-key-demo_"] button:hover{background:rgba(31,157,97,.1) !important;}
[class*="st-key-demo_"] button p::before{content:"•"; color:var(--brand); padding-inline-end:8px;}

/* sidebar: brand block, user card, wave footer */
[data-testid="stSidebar"]{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 120' preserveAspectRatio='none'%3E%3Cpath d='M0 60 C80 10 160 100 260 60 S370 30 400 45 V120 H0Z' fill='%231f9d61' fill-opacity='.18'/%3E%3Cpath d='M0 90 C90 50 180 120 280 85 S370 70 400 80 V120 H0Z' fill='%231f9d61' fill-opacity='.28'/%3E%3C/svg%3E") bottom/100% 120px no-repeat,
  linear-gradient(180deg,#0f3d29 0%, #0b2c1e 100%);}
.pg-side-brand{display:flex; flex-direction:column; align-items:center; text-align:center; gap:4px;
  padding-bottom:12px; border-bottom:1px solid rgba(255,255,255,.14);}
.pg-side-brand .pg-badge{width:54px; height:54px; font-size:30px; background:var(--brand); border-radius:14px;}
.pg-side-name{font-family:'Sora',sans-serif; font-weight:700; font-size:1.15rem;}
.pg-side-sub{font-size:.75rem; opacity:.75; line-height:1.4;}
.pg-user{display:flex; align-items:center; gap:10px; margin-top:12px; padding:9px 11px; font-size:.8rem;
  line-height:1.35; background:rgba(255,255,255,.07); border-radius:12px;}
.pg-user small{opacity:.7;}
.pg-avatar{flex:0 0 36px; height:36px; border-radius:50%; background:var(--brand); display:flex;
  align-items:center; justify-content:center; font-weight:700;}

/* tabs as separate chips */
.stTabs [role="tablist"]{background:transparent; border:0; box-shadow:none; padding:2px 0 6px !important; gap:8px;}
.stTabs [role="tab"]{background:var(--card); border:1px solid var(--line) !important; height:42px;
  padding:0 14px !important;}

/* live monitor stat cards */
.stApp h3{font-size:1.35rem;}
[class*="st-key-kpi_"] [data-testid="stMetric"]{border:1px solid var(--line); min-height:128px;}
.st-key-kpi_count [data-testid="stMetric"]{background:linear-gradient(160deg,var(--card) 40%,rgba(31,157,97,.16));}
.st-key-kpi_suspected [data-testid="stMetric"]{background:linear-gradient(160deg,var(--card) 40%,rgba(225,29,72,.14));}
.st-key-kpi_abnormal [data-testid="stMetric"]{background:linear-gradient(160deg,var(--card) 40%,rgba(245,158,11,.18));}
.st-key-kpi_fps [data-testid="stMetric"]{background:linear-gradient(160deg,var(--card) 40%,rgba(99,102,241,.16));}
.st-key-kpi_suspected [data-testid="stMetricValue"]{color:var(--danger);}

/* icons inside labels keep the icon font in Arabic too */
[data-testid="stSidebar"] [data-testid="stExpanderIcon"], .stApp [data-testid="stExpanderIcon"],
.stApp span[role="img"][aria-label$="icon"], [data-testid="stSidebar"] span[role="img"][aria-label$="icon"]{
  font-family:'Material Symbols Rounded' !important;}
"""

# ------------------------------------------------------------------ dark theme
_DARK = """
:root{
  --ink:#e9f1ec; --muted:#9db3a8; --line:#243a30;
  --bg:#0e1712; --card:#16241d;
  --app-grad: radial-gradient(1200px 400px at 80% -10%, #16352479 0%, rgba(14,23,18,0) 60%);
}
.stApp, .stApp p, .stApp li, .stApp span, .stApp label, .stApp h1,.stApp h2,.stApp h3,.stApp h4{color:var(--ink);}
.stTextInput input, .stNumberInput input, .stTextArea textarea,
[data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="select"]>div{
  background:#13201a !important; color:#e9f1ec !important; border-color:#243a30 !important;}
.stButton>button{background:var(--card); color:var(--ink);}
[data-testid="stMetricValue"]{color:#39c483;}
.pg-chip.ok{background:#12301f; color:#49c98a;} .pg-chip.warn{background:#352610; color:#e0a94c;}
.pg-chip.bad{background:#3a1420; color:#f0748f;}
.pg-demo{background:#13231b; color:#9db3a8;}
/* status badge under a metric: dark fill so its text stays readable */
[data-testid="stMetricDelta"]{background:#21352b !important;}
"""

# ------------------------------------------------------------------ RTL (Arabic)
_RTL = """
.stApp, [data-testid="stSidebar"]{direction:rtl;}
html, body, [class*="css"], .stApp, [data-testid="stSidebar"] *{font-family:'Cairo','Inter',sans-serif;}
.pg-header{direction:rtl;} .block-container{text-align:right;}
[data-testid="stSidebar"] label, .stApp p, .stApp label{text-align:right;}
.stTabs [data-baseweb="tab-list"]{direction:rtl;}
/* a closed sidebar must not linger over the page in right-to-left mode */
[data-testid="stSidebar"][data-collapsed="true"]{opacity:0; pointer-events:none;}
/* the Arabic font must not replace the icon font, or icons show as words */
.stApp [data-testid="stIconMaterial"],
[data-testid="stSidebar"] [data-testid="stIconMaterial"]{
  font-family:'Material Symbols Rounded' !important; direction:ltr;}
"""


def inject(theme: str = "light", lang: str = "en"):
    css = _BASE
    if theme == "dark":
        css += _DARK
    if lang == "ar":
        css += _RTL
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def header(detector_label: str, farm: str, house: str, age: int, t):
    st.markdown(f"""
<div class="pg-header">
  <div class="pg-badge">🐔</div>
  <div>
    <p class="pg-title">{t('app_title')}</p>
    <p class="pg-sub">{t('app_sub')}</p>
  </div>
  <div class="pg-spacer"></div>
  <div class="pg-pill">🎥 {detector_label}</div>
  <div class="pg-pill">🏠 {farm} / {house}</div>
  <div class="pg-pill">📅 {age} {('يوم' if t('language')=='اللغة' else 'd')}</div>
</div>
""", unsafe_allow_html=True)


def chip(text: str, kind: str = "ok") -> str:
    return f'<span class="pg-chip {kind}">{text}</span>'
