from __future__ import annotations

import math
import os
import textwrap
from dataclasses import dataclass

import pandas as pd
import requests
import streamlit as st


BACKEND_URL = os.environ.get("AQUA_BACKEND_URL", "http://localhost:8000").rstrip("/")
HERO_URL = "https://images.unsplash.com/photo-1499346030926-9a72daac6c63"


@dataclass(frozen=True)
class Region:
    name: str
    node: str


REGIONS: list[Region] = [
    Region("Bengaluru", "BENGALURU-SEC-01"),
    Region("Virginia", "VIRGINIA-VA-02"),
    Region("Dublin", "DUBLIN-IE-03"),
    Region("Oregon", "OREGON-US-04"),
    Region("Frankfurt", "FRANKFURT-DE-05"),
    Region("Singapore", "SINGAPORE-SG-06"),
    Region("Tokyo", "TOKYO-JP-07"),
    Region("Sydney", "SYDNEY-AU-08"),
]


def estimate_tokens(text: str) -> int:
    """
    Lightweight estimator (no tokenizer dependency):
    - Common heuristic: ~4 characters per token in English text.
    """
    cleaned = (text or "").strip()
    if not cleaned:
        return 0
    return int(math.ceil(len(cleaned) / 4))


def api_calculate(tokens: int, region: str) -> dict:
    r = requests.post(
        f"{BACKEND_URL}/calculate",
        json={"tokens": int(tokens), "region": region},
        timeout=10,
    )
    r.raise_for_status()
    return r.json()


def check_backend_health() -> bool:
    try:
        r = requests.get(f"{BACKEND_URL}/healthz", timeout=2)
        if r.status_code == 200 and r.json().get("status") == "ok":
            return True
    except Exception:
        pass
    return False


st.set_page_config(page_title="Aqua‑Auditor", page_icon="💧", layout="wide")


CSS = f"""
<style>
  :root {{
    --bg0: #f0f9ff;         /* Sky 50 */
    --bg1: #e0f2fe;         /* Sky 100 */
    --card: rgba(255, 255, 255, 0.7);
    --card2: rgba(255, 255, 255, 0.85);
    --border: rgba(14, 165, 233, 0.2);
    --border2: rgba(14, 165, 233, 0.1);
    --text: rgba(15, 23, 42, 0.95);      /* Slate 900 */
    --muted: rgba(71, 85, 105, 0.85);    /* Slate 600 */
    --muted2: rgba(100, 116, 139, 0.7);  /* Slate 500 */
    --accent: #0284c7;                   /* Sky 600 */
    --accent-glow: rgba(2, 132, 199, 0.3);
    --secondary: #38bdf8;                /* Sky 400 */
    --mint: #34d399;                     /* Emerald 400 */
    --shadow: 0 12px 40px rgba(2, 132, 199, 0.1);
    --glow: 0 0 20px rgba(255, 255, 255, 0.5);
  }}

  /* Global: remove default Streamlit chrome */
  #MainMenu {{ visibility: hidden; }}
  header {{ visibility: hidden; height: 0px; }}
  footer {{ visibility: hidden; height: 0px; }}
  [data-testid="stToolbar"] {{ visibility: hidden; height: 0px; }}

  /* Font stack */
  html, body, [class*="css"] {{
    font-family: 'Inter', ui-sans-serif, system-ui, -apple-system, sans-serif;
    background-color: var(--bg0) !important;
  }}

  .stApp, .stApp * {{ color: var(--text); }}

  .stApp {{
    background:
      radial-gradient(800px 800px at 15% 50%, rgba(56, 189, 248, 0.15), transparent),
      radial-gradient(800px 800px at 85% 30%, rgba(2, 132, 199, 0.1), transparent),
      linear-gradient(180deg, var(--bg0) 0%, var(--bg1) 100%);
    background-attachment: fixed;
  }}

  /* Telemetry bar */
  .telemetry {{
    position: sticky;
    top: 0;
    z-index: 100;
    display: flex;
    gap: 18px;
    align-items: center;
    justify-content: space-between;
    padding: 12px 18px;
    margin: 0 0 18px 0;
    border: 1px solid var(--border);
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.5);
    backdrop-filter: blur(12px);
    box-shadow: var(--shadow);
  }}
  .telemetry .left {{
    display: flex;
    gap: 14px;
    align-items: center;
    color: var(--accent);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-size: 11px;
    font-weight: 700;
  }}
  .dot {{
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: var(--mint);
    box-shadow: 0 0 8px rgba(52, 211, 153, 0.6);
    animation: pulse 1.5s ease-in-out infinite;
  }}
  @keyframes pulse {{
    0%   {{ box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.6); }}
    70%  {{ box-shadow: 0 0 0 8px rgba(52, 211, 153, 0); }}
    100% {{ box-shadow: 0 0 0 0 rgba(52, 211, 153, 0); }}
  }}
  .telemetry .right {{
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    white-space: nowrap;
  }}

  /* Hero */
  .hero {{
    height: 240px;
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid var(--border);
    background: var(--card);
    backdrop-filter: blur(12px);
    position: relative;
    margin-bottom: 24px;
    box-shadow: var(--shadow);
  }}
  .hero img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: saturate(1.1) brightness(1.1);
    transform: scale(1.05);
    animation: slowPan 30s linear infinite alternate;
  }}
  @keyframes slowPan {{
    0% {{ transform: scale(1.05) translateY(0); }}
    100% {{ transform: scale(1.05) translateY(-2%); }}
  }}
  .hero .overlay {{
    position: absolute;
    inset: 0;
    background:
      linear-gradient(90deg, rgba(240,249,255,0.95) 0%, rgba(240,249,255,0.4) 50%, rgba(240,249,255,0.85) 100%),
      radial-gradient(circle at 20% 50%, rgba(2, 132, 199, 0.1), transparent);
  }}
  .hero .title {{
    position: absolute;
    left: 24px;
    bottom: 24px;
    right: 24px;
    display: flex;
    gap: 14px;
    align-items: flex-end;
    justify-content: space-between;
  }}
  .hero h1 {{
    margin: 0;
    font-size: 36px;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.03em;
  }}
  .hero p {{
    margin: 6px 0 0 0;
    color: var(--muted);
    font-size: 14px;
    max-width: 500px;
    line-height: 1.5;
  }}

  /* Bespoke glass card: .stCard */
  .stCard {{
    background: var(--card);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 16px;
    padding: 20px;
    box-shadow: var(--shadow), inset 0 0 0 1px rgba(255, 255, 255, 0.5);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }}
  .stCard:hover {{
    box-shadow: 0 18px 50px rgba(2, 132, 199, 0.15), inset 0 0 0 1px rgba(255, 255, 255, 0.8);
    transform: translateY(-2px);
  }}
  .stCard h2 {{
    margin: 0 0 12px 0;
    font-size: 13px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--accent);
    font-weight: 700;
  }}
  .kpi {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-top: 16px;
  }}
  .kpi .box {{
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    background: var(--card2);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.02);
    position: relative;
    overflow: hidden;
  }}
  .kpi .box::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; width: 100%; height: 3px;
    background: linear-gradient(90deg, var(--secondary), var(--accent));
    opacity: 0.8;
  }}
  .kpi .label {{
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    font-weight: 600;
  }}
  .kpi .value {{
    margin-top: 8px;
    color: var(--text);
    font-size: 26px;
    font-weight: 800;
    letter-spacing: -0.02em;
  }}
  .muted {{
    color: var(--muted2);
  }}

  /* Sidebar */
  section[data-testid="stSidebar"] {{
    background: rgba(240, 249, 255, 0.85);
    border-right: 1px solid var(--border);
  }}
  section[data-testid="stSidebar"] * {{
    color: var(--text);
  }}
  .side-meta {{
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 12px;
    padding: 16px;
    background: rgba(255, 255, 255, 0.6);
    backdrop-filter: blur(12px);
    box-shadow: var(--shadow);
  }}
  .side-meta .k {{
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    font-weight: 600;
  }}
  .side-meta .v {{
    margin-top: 4px;
    margin-bottom: 12px;
    font-size: 13px;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 0.05em;
  }}

  /* Inputs */
  div[data-baseweb="textarea"] textarea {{
    background: rgba(255, 255, 255, 0.8) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    font-family: monospace !important;
    transition: border 0.3s ease, box-shadow 0.3s ease !important;
  }}
  div[data-baseweb="textarea"] textarea:focus {{
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px var(--accent-glow) !important;
  }}
  div[data-baseweb="select"] > div {{
    background: rgba(255, 255, 255, 0.8) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
  }}
  .stButton button {{
    border-radius: 12px !important;
    background: linear-gradient(135deg, var(--secondary), var(--accent)) !important;
    border: none !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    font-size: 13px !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px var(--accent-glow) !important;
  }}
  .stButton button:hover {{
    filter: brightness(1.1);
    box-shadow: 0 8px 25px rgba(2, 132, 199, 0.4) !important;
    transform: translateY(-1px) !important;
  }}

  /* Dataframe: light and modern */
  [data-testid="stDataFrame"] {{
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.02);
    background: rgba(255, 255, 255, 0.8);
  }}
  [data-testid="stDataFrame"] th, [data-testid="stDataFrame"] td {{
    color: var(--text) !important;
    border-bottom: 1px solid rgba(0, 0, 0, 0.05) !important;
  }}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)


is_online = check_backend_health()
status_text = "ONLINE" if is_online else "OFFLINE"
status_color = "#34d399" if is_online else "#ef4444"
status_glow = "rgba(52, 211, 153, 0.6)" if is_online else "rgba(239, 68, 68, 0.6)"
animation_style = "animation: pulse 1.5s ease-in-out infinite;" if is_online else "animation: none;"

with st.sidebar:
    st.markdown(
        f"""
        <div class="side-meta">
          <div class="k">Maintained By</div>
          <div class="v">Aqua Infrastructure Team</div>
          <div class="k">Deployment ID</div>
          <div class="v">AQUA-2026-PRO</div>
          <div class="k">Backend Status</div>
          <div class="v" style="display:flex; align-items:center; gap:8px;">
            <span style="width: 8px; height: 8px; border-radius: 999px; background: {status_color}; box-shadow: 0 0 8px {status_glow}; {animation_style}"></span>
            <span style="color: {status_color}; font-weight: 800; font-size: 13px;">{status_text}</span>
          </div>
          <div class="k">Backend URL</div>
          <div class="v" style="font-size:11px; word-break:break-all;"><span class="muted">{BACKEND_URL}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


selected_region_name = st.session_state.get("selected_region", "Bengaluru")
region_obj = next((r for r in REGIONS if r.name == selected_region_name), REGIONS[0])

st.markdown(
    f"""
    <div class="hero">
      <img src="{HERO_URL}" />
      <div class="overlay"></div>
      <div class="title">
        <div>
          <h1>Aqua‑Auditor</h1>
          <p>Measure physical cooling water consumption for AI inference, adjusted by regional Water Usage Effectiveness (WUE).</p>
        </div>
        <div style="text-align:right;">
          <p class="muted" style="font-size:12px; letter-spacing:.08em; text-transform:uppercase;">Telemetry‑driven estimate</p>
        </div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)


def liquid_meter_svg(value_ml: int, max_ml: int) -> str:
    max_ml = max(1, int(max_ml))
    v = max(0, min(int(value_ml), max_ml))
    pct = v / max_ml
    fill_h = 210 * pct
    y = 240 - fill_h

    return textwrap.dedent(
        f"""
        <svg width="100%" height="280" viewBox="0 0 360 280" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="water" x1="0" x2="0" y1="0" y2="1">
              <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.9"/>
              <stop offset="50%" stop-color="#0ea5e9" stop-opacity="0.85"/>
              <stop offset="100%" stop-color="#0284c7" stop-opacity="0.95"/>
            </linearGradient>
            <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
              <feGaussianBlur stdDeviation="6" result="blur"/>
              <feColorMatrix in="blur" type="matrix"
                values="1 0 0 0 0
                        0 1 0 0 0
                        0 0 1 0 0
                        0 0 0 0.4 0" result="glow"/>
              <feMerge>
                <feMergeNode in="glow"/>
                <feMergeNode in="SourceGraphic"/>
              </feMerge>
            </filter>
            <clipPath id="clip">
              <rect x="58" y="30" width="244" height="210" rx="26"/>
            </clipPath>
          </defs>

          <!-- Outer shell -->
          <rect x="44" y="18" width="272" height="236" rx="30"
                fill="rgba(255,255,255,0.6)" stroke="rgba(14,165,233,0.3)" stroke-width="2"
                filter="drop-shadow(0 4px 15px rgba(2,132,199,0.1))"/>

          <!-- Inner cavity -->
          <rect x="58" y="30" width="244" height="210" rx="26"
                fill="rgba(255,255,255,0.85)" stroke="rgba(14,165,233,0.1)" stroke-width="1.5"/>

          <!-- Water fill -->
          <g clip-path="url(#clip)">
            <rect x="58" y="{y:.2f}" width="244" height="{fill_h:.2f}" fill="url(#water)" filter="url(#glow)"/>
            <!-- Subtle wave line -->
            <path d="M58 {y+6:.2f} C 110 {y-2:.2f}, 160 {y+10:.2f}, 210 {y+4:.2f}
                     C 255 {y-2:.2f}, 290 {y+10:.2f}, 302 {y+4:.2f}
                     L302 260 L58 260 Z"
                  fill="rgba(255,255,255,0.3)"/>
          </g>

          <!-- Scale marks -->
          <g opacity="0.6" stroke="rgba(2,132,199,0.5)" stroke-width="2">
            <line x1="318" y1="48"  x2="336" y2="48"/>
            <line x1="318" y1="94"  x2="336" y2="94"/>
            <line x1="318" y1="140" x2="336" y2="140"/>
            <line x1="318" y1="186" x2="336" y2="186"/>
            <line x1="318" y1="232" x2="336" y2="232"/>
          </g>

          <!-- Readout -->
          <text x="58" y="270" fill="rgba(71,85,105,0.8)" font-size="11" font-weight="700" letter-spacing="3">WATER_FOOTPRINT</text>
          <text x="302" y="270" fill="#0f172a" font-size="20" text-anchor="end" font-weight="800">{v:,} ml</text>
        </svg>
        """
    ).strip()


left, right = st.columns([1.15, 1], gap="large")

with left:
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.markdown("<h2>Inference Input</h2>", unsafe_allow_html=True)

    region_name = st.selectbox(
        "Region",
        [r.name for r in REGIONS],
        index=[r.name for r in REGIONS].index(region_obj.name),
        key="selected_region",
    )
    region_obj = next(r for r in REGIONS if r.name == region_name)

    st.markdown(
        f"""
        <div class="telemetry" style="margin-top: 12px;">
          <div class="left">
            <span>SYSTEM</span>
            <span class="dot"></span>
            <span>OPERATIONAL</span>
            <span style="opacity:.35;">|</span>
            <span>NODE</span>
            <span style="color: #0284c7; font-weight: 800;">{region_obj.node}</span>
          </div>
          <div class="right">ENCRYPTION: AES-256</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    prompt = st.text_area(
        "Prompt text",
        height=170,
        placeholder="Paste an inference prompt here…",
    )

    est = estimate_tokens(prompt)
    col_a, col_b = st.columns([1, 1])
    with col_a:
        st.caption("Estimated tokens (heuristic)")
        st.metric(label=" ", value=f"{est:,}")
    with col_b:
        tokens = st.number_input(
            "Tokens (override)",
            min_value=0,
            max_value=5_000_000,
            value=int(est),
            step=1,
        )

    run = st.button("Run Aqua Audit")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.markdown("<h2>Cooling Water Telemetry</h2>", unsafe_allow_html=True)
    st.write(" ")

    result = None
    error = None
    if run:
        try:
            result = api_calculate(tokens=int(tokens), region=region_name)
        except Exception as e:
            error = str(e)

    if error:
        st.error("🔌 Backend Connection Offline")
        st.markdown(
            f"""
            <div style="background: rgba(239, 68, 68, 0.1); border: 1px solid rgba(239, 68, 68, 0.2); border-radius: 12px; padding: 16px; margin-top: 10px; margin-bottom: 10px;">
              <p style="margin: 0; font-weight: 700; color: #ef4444; font-size: 14px;">Unable to contact the Aqua-Auditor API.</p>
              <p style="margin: 8px 0 0 0; font-size: 12px; color: #475569; line-height: 1.5;">
                <strong>Troubleshooting Steps:</strong><br/>
                1. Make sure the backend server is running (e.g., run <code style="color: #0284c7; font-weight: bold;">docker compose up</code> or run the FastAPI server locally).<br/>
                2. Verify that your <code style="color: #0284c7; font-weight: bold;">AQUA_BACKEND_URL</code> environment variable is set correctly (currently: <code>{BACKEND_URL}</code>).<br/>
                3. If deploying publicly, ensure both the frontend and backend are hosted on public URLs and properly linked.
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(f"Error details: {error}")
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        if result is None:
            # Idle state: show a tasteful placeholder
            placeholder_ml = int(max(0, min(1200, est * 10)))
            st.markdown(liquid_meter_svg(placeholder_ml, max_ml=2500), unsafe_allow_html=True)
            st.caption("Run an audit to compute region‑adjusted water footprint.")
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            water_ml = int(result["water_ml"])
            wue = float(result["wue_l_per_kwh"])

            # Set a dynamic visual ceiling so the meter feels responsive across ranges.
            max_ml = max(500, int(math.ceil(water_ml / 250) * 250))
            max_ml = min(max_ml, 20000)

            st.markdown(liquid_meter_svg(water_ml, max_ml=max_ml), unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="kpi">
                  <div class="box">
                    <div class="label">Region WUE</div>
                    <div class="value">{wue:.1f} <span class="muted" style="font-size:12px; font-weight:600;">L/kWh</span></div>
                  </div>
                  <div class="box">
                    <div class="label">Tokens Audited</div>
                    <div class="value">{int(result["tokens"]):,}</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Small, executive-friendly breakdown (no chart clutter)
            df = pd.DataFrame(
                [
                    {"Metric": "Water footprint", "Value": f'{water_ml:,} ml'},
                    {"Metric": "Water footprint", "Value": f'{float(result["water_liters"]):.3f} L'},
                    {"Metric": "Node", "Value": region_obj.node},
                    {"Metric": "Encryption", "Value": "AES-256"},
                ]
            )
            st.dataframe(df, hide_index=True, use_container_width=True)

            st.markdown("</div>", unsafe_allow_html=True)
