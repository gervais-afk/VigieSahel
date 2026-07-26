import streamlit as st
from datetime import datetime
from pathlib import Path


def inject_custom_css():
    """Injecte un système de design d'élite — Thème Sahel Émeraude, Or & Sable Ultra-Moderne."""
    st.markdown("""
        <style>
        /* ===== GOOGLE FONTS ===== */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap');

        /* ===== DESIGN TOKENS ===== */
        :root {
            --vs-primary: #2D6A4F;
            --vs-primary-dark: #1B4332;
            --vs-primary-light: #40916C;
            --vs-accent: #D4A843;
            --vs-accent-dark: #B58A2D;
            --vs-accent-light: #F9E7B9;
            --vs-bg: #FAF9F5;
            --vs-surface: #FFFFFF;
            --vs-surface-alt: #F4F2E9;
            --vs-border: #E5E2D5;
            --vs-border-light: #F0EDE2;
            --vs-text: #1E293B;
            --vs-text-secondary: #64748B;
            --vs-text-muted: #94A3B8;
            --vs-shadow-sm: 0 2px 4px rgba(27, 67, 50, 0.04);
            --vs-shadow-md: 0 8px 20px rgba(27, 67, 50, 0.06), 0 2px 6px rgba(0, 0, 0, 0.03);
            --vs-shadow-lg: 0 16px 36px rgba(27, 67, 50, 0.1), 0 4px 12px rgba(0, 0, 0, 0.04);
            --vs-shadow-glow: 0 0 20px rgba(45, 106, 79, 0.15);
            --vs-radius: 16px;
            --vs-radius-sm: 10px;
            --vs-radius-xs: 6px;
            --vs-transition: all 0.28s cubic-bezier(0.4, 0, 0.2, 1);
        }

        /* ===== BASE RESET & TYPOGRAPHY ===== */
        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
            background-color: var(--vs-bg) !important;
            color: var(--vs-text) !important;
        }

        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', 'Inter', sans-serif !important;
            color: var(--vs-primary-dark) !important;
            letter-spacing: -0.025em !important;
        }

        h1 { font-weight: 800 !important; font-size: 2.25rem !important; line-height: 1.2 !important; }
        h2 { font-weight: 700 !important; font-size: 1.65rem !important; line-height: 1.25 !important; }
        h3 { font-weight: 600 !important; font-size: 1.25rem !important; color: var(--vs-text) !important; }

        p, span, label, div { font-family: 'Inter', sans-serif !important; }

        /* ===== SIDEBAR STYLING ===== */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #F5F3EC 0%, #EBE8DC 100%) !important;
            border-right: 1px solid var(--vs-border) !important;
            padding-top: 0.5rem !important;
        }

        [data-testid="stSidebar"] * {
            color: var(--vs-text) !important;
        }

        /* Sidebar Navigation Item Hover & Active */
        [data-testid="stSidebarNav"] li div[data-testid="stSidebarNavItem"] {
            border-radius: var(--vs-radius-sm) !important;
            margin: 3px 10px !important;
            padding: 4px 8px !important;
            transition: var(--vs-transition) !important;
        }

        [data-testid="stSidebarNav"] li div[data-testid="stSidebarNavItem"]:hover {
            background-color: rgba(45, 106, 79, 0.09) !important;
            transform: translateX(3px) !important;
        }

        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: linear-gradient(135deg, rgba(45, 106, 79, 0.15) 0%, rgba(45, 106, 79, 0.08) 100%) !important;
            border-left: 4px solid var(--vs-primary) !important;
            font-weight: 700 !important;
            color: var(--vs-primary-dark) !important;
            box-shadow: var(--vs-shadow-sm) !important;
        }

        /* ===== METRIC CARDS (st.metric) ===== */
        [data-testid="stMetric"] {
            background: var(--vs-surface) !important;
            padding: 1.35rem 1.5rem !important;
            border-radius: var(--vs-radius) !important;
            box-shadow: var(--vs-shadow-sm) !important;
            border: 1px solid var(--vs-border) !important;
            text-align: center !important;
            transition: var(--vs-transition) !important;
            position: relative;
            overflow: hidden;
        }

        [data-testid="stMetric"]::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 4px;
            background: linear-gradient(90deg, var(--vs-primary), var(--vs-accent));
            border-radius: var(--vs-radius) var(--vs-radius) 0 0;
        }

        [data-testid="stMetric"]:hover {
            transform: translateY(-4px) !important;
            box-shadow: var(--vs-shadow-lg) !important;
            border-color: var(--vs-primary-light) !important;
        }

        [data-testid="stMetric"] [data-testid="stMetricLabel"] {
            font-weight: 600 !important;
            color: var(--vs-text-secondary) !important;
            font-size: 0.82rem !important;
            text-transform: uppercase !important;
            letter-spacing: 0.05em !important;
        }

        [data-testid="stMetric"] [data-testid="stMetricValue"] {
            font-family: 'Outfit', sans-serif !important;
            font-weight: 800 !important;
            color: var(--vs-primary-dark) !important;
            font-size: 1.85rem !important;
        }

        /* ===== CONTAINER CARDS ===== */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--vs-surface) !important;
            border-radius: var(--vs-radius) !important;
            box-shadow: var(--vs-shadow-sm) !important;
            border: 1px solid var(--vs-border) !important;
            padding: 1.5rem !important;
            margin-bottom: 1.25rem !important;
            transition: var(--vs-transition) !important;
        }

        [data-testid="stVerticalBlockBorderWrapper"]:hover {
            box-shadow: var(--vs-shadow-md) !important;
            border-color: rgba(45, 106, 79, 0.2) !important;
        }

        /* ===== BUTTONS ===== */
        .stButton>button {
            border-radius: var(--vs-radius-sm) !important;
            font-weight: 600 !important;
            font-family: 'Inter', sans-serif !important;
            font-size: 0.875rem !important;
            letter-spacing: 0.01em !important;
            border: 1.5px solid var(--vs-primary) !important;
            background: var(--vs-surface) !important;
            color: var(--vs-primary) !important;
            transition: var(--vs-transition) !important;
            padding: 0.6rem 1.35rem !important;
            box-shadow: var(--vs-shadow-sm) !important;
            cursor: pointer !important;
        }

        .stButton>button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 18px rgba(45, 106, 79, 0.25) !important;
            background: var(--vs-primary) !important;
            color: white !important;
        }

        .stButton>button:active {
            transform: translateY(0) !important;
        }

        /* Primary action button styling modifier */
        .stButton>button[kind="primary"] {
            background: linear-gradient(135deg, var(--vs-primary) 0%, var(--vs-primary-dark) 100%) !important;
            color: white !important;
            border: none !important;
        }

        .stButton>button[kind="primary"]:hover {
            box-shadow: 0 8px 24px rgba(27, 67, 50, 0.35) !important;
            transform: translateY(-2px) !important;
        }

        /* ===== DOWNLOAD BUTTON ===== */
        .stDownloadButton>button {
            border-radius: var(--vs-radius-sm) !important;
            font-weight: 600 !important;
            border: 1.5px solid var(--vs-accent-dark) !important;
            background: var(--vs-surface) !important;
            color: var(--vs-accent-dark) !important;
            transition: var(--vs-transition) !important;
            padding: 0.6rem 1.35rem !important;
        }

        .stDownloadButton>button:hover {
            background: var(--vs-accent-dark) !important;
            color: white !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 18px rgba(212, 168, 67, 0.3) !important;
        }

        /* ===== SELECT & INPUT CONTROLS ===== */
        div[data-baseweb="select"] > div {
            background-color: var(--vs-surface) !important;
            border: 1.5px solid var(--vs-border) !important;
            border-radius: var(--vs-radius-sm) !important;
            color: var(--vs-text) !important;
            transition: var(--vs-transition) !important;
        }

        div[data-baseweb="select"] > div:focus-within {
            border-color: var(--vs-primary) !important;
            box-shadow: 0 0 0 3px rgba(45, 106, 79, 0.15) !important;
        }

        input, textarea {
            background-color: var(--vs-surface) !important;
            border: 1.5px solid var(--vs-border) !important;
            border-radius: var(--vs-radius-sm) !important;
            color: var(--vs-text) !important;
            transition: var(--vs-transition) !important;
        }

        input:focus, textarea:focus {
            border-color: var(--vs-primary) !important;
            box-shadow: 0 0 0 3px rgba(45, 106, 79, 0.15) !important;
        }

        /* ===== TABS ===== */
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px !important;
            background: var(--vs-surface-alt) !important;
            border-radius: var(--vs-radius-sm) !important;
            padding: 5px !important;
            border: 1px solid var(--vs-border) !important;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
            padding: 8px 18px !important;
            color: var(--vs-text-secondary) !important;
            transition: var(--vs-transition) !important;
        }

        .stTabs [aria-selected="true"] {
            background: var(--vs-surface) !important;
            box-shadow: var(--vs-shadow-sm) !important;
            color: var(--vs-primary-dark) !important;
            font-weight: 700 !important;
        }

        /* ===== DIVIDER ===== */
        hr {
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, var(--vs-border), transparent) !important;
            margin: 1.75rem 0 !important;
        }

        /* ===== DATAFRAMES ===== */
        [data-testid="stDataFrame"] {
            border-radius: var(--vs-radius) !important;
            overflow: hidden !important;
            box-shadow: var(--vs-shadow-sm) !important;
            border: 1px solid var(--vs-border) !important;
        }

        /* ===== EXPANDERS ===== */
        [data-testid="stExpander"] {
            border: 1px solid var(--vs-border) !important;
            border-radius: var(--vs-radius) !important;
            box-shadow: var(--vs-shadow-sm) !important;
            background: var(--vs-surface) !important;
            transition: var(--vs-transition) !important;
        }

        [data-testid="stExpander"]:hover {
            box-shadow: var(--vs-shadow-md) !important;
        }

        /* ===== ALERTS ===== */
        [data-testid="stAlert"] {
            border-radius: var(--vs-radius-sm) !important;
            font-size: 0.9rem !important;
            border: 1px solid rgba(0,0,0,0.06) !important;
        }

        /* ===== ANIMATION ===== */
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(14px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .stMainBlockContainer > div > div > div {
            animation: fadeInUp 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        }

        /* ===== SCROLLBAR ===== */
        ::-webkit-scrollbar { width: 7px; height: 7px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb {
            background: var(--vs-border);
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover { background: var(--vs-text-muted); }
        </style>
    """, unsafe_allow_html=True)


def apply_plotly_theme(fig):
    """Applique un thème graphique épuré et moderne aux figures Plotly."""
    fig.update_layout(
        font_family="Inter, sans-serif",
        font_color="#1E293B",
        title_font_family="Outfit, sans-serif",
        title_font_size=18,
        title_font_color="#1B4332",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(244, 242, 233, 0.4)",
        margin=dict(l=40, r=30, t=50, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=12)
        ),
        xaxis=dict(
            gridcolor="#E5E2D5",
            zerolinecolor="#E5E2D5",
            showline=True,
            linecolor="#E5E2D5"
        ),
        yaxis=dict(
            gridcolor="#E5E2D5",
            zerolinecolor="#E5E2D5",
            showline=True,
            linecolor="#E5E2D5"
        )
    )
    return fig


def page_header(icon_path, title: str, subtitle: str = ""):
    """Affiche un en-tête de page moderne avec icône, titre et sous-titre."""
    st.markdown("""
        <div style="
            height: 4px;
            background: linear-gradient(90deg, #2D6A4F 0%, #D4A843 50%, #2D6A4F 100%);
            border-radius: 4px;
            margin-bottom: 1.5rem;
        "></div>
    """, unsafe_allow_html=True)

    col_icon, col_title = st.columns([1, 8])
    with col_icon:
        p = Path(icon_path) if not isinstance(icon_path, Path) else icon_path
        if p.exists():
            st.image(str(p), width=72)
        else:
            st.markdown("<div style='font-size:3rem;'>🌍</div>", unsafe_allow_html=True)
    with col_title:
        st.markdown(f"""
            <h1 style="margin-bottom: 0.15rem; padding-bottom: 0;">{title}</h1>
        """, unsafe_allow_html=True)
        if subtitle:
            st.markdown(f"""
                <p style="
                    color: #64748B;
                    font-size: 1.05rem;
                    margin-top: 0;
                    font-weight: 400;
                    line-height: 1.5;
                ">{subtitle}</p>
            """, unsafe_allow_html=True)


def page_footer():
    """Affiche un pied de page professionnel au bas de chaque page."""
    year = datetime.now().year
    st.markdown(f"""
        <div style="
            margin-top: 4rem;
            padding: 1.5rem 2rem;
            border-top: 1px solid #E5E2D5;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.75rem;
            background: #F4F2E9;
            border-radius: 12px;
        ">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="
                    width: 9px; height: 9px;
                    background: #2D6A4F;
                    border-radius: 50%;
                    display: inline-block;
                    box-shadow: 0 0 8px rgba(45,106,79,0.5);
                    animation: pulse 2s infinite;
                "></div>
                <span style="color: #475569; font-size: 0.82rem; font-weight: 600;">
                    Système d'IA Opérationnel · Version 2.0
                </span>
            </div>
            <span style="color: #64748B; font-size: 0.8rem;">
                © {year} <strong style="color: #1B4332;">VigieSahel</strong> · Plateforme d'Anticipation & Résilience
            </span>
        </div>
        <style>
            @keyframes pulse {{
                0%, 100% {{ opacity: 1; transform: scale(1); }}
                50% {{ opacity: 0.35; transform: scale(0.85); }}
            }}
        </style>
    """, unsafe_allow_html=True)


def metric_card_html(icon: str, label: str, value: str, color: str = "#2D6A4F", link_target: str | None = None) -> str:
    """Retourne le HTML d'une carte de métrique stylisée."""
    card_content = f"""
    <div style="
        background: #FFFFFF;
        border: 1px solid #E5E2D5;
        border-radius: 14px;
        padding: 1.25rem 1.5rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(27,67,50,0.04);
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
        cursor: {'pointer' if link_target else 'default'};
    ">
        <div style="
            position: absolute; top: 0; left: 0; right: 0; height: 4px;
            background: linear-gradient(90deg, {color}, {color}88);
        "></div>
        <div style="font-size: 1.8rem; margin-bottom: 0.25rem;">{icon}</div>
        <div style="
            font-family: 'Outfit', sans-serif;
            font-weight: 800;
            font-size: 1.6rem;
            color: {color};
            margin-bottom: 0.2rem;
        ">{value}</div>
        <div style="
            font-size: 0.78rem;
            color: #64748B;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        ">{label}</div>
    </div>
    """
    if link_target:
        return f"""<a href="{link_target}" target="_self" style="text-decoration: none; display: block;">{card_content}</a>"""
    return card_content


def status_badge(text: str, status: str = "success") -> str:
    """Retourne le HTML d'un badge d'état élégant."""
    colors = {
        "success": ("#1B4332", "#E8F5E9"),
        "warning": ("#854D0E", "#FEF3C7"),
        "danger":  ("#991B1B", "#FEE2E2"),
        "info":    ("#1E40AF", "#DBEAFE"),
    }
    fg, bg = colors.get(status, colors["info"])
    return f"""
    <span style="
        display: inline-block;
        background: {bg};
        color: {fg};
        font-weight: 700;
        font-size: 0.76rem;
        padding: 4px 12px;
        border-radius: 20px;
        letter-spacing: 0.03em;
        border: 1px solid {fg}25;
    ">{text}</span>
    """


def render_hero_section():
    """Affiche la section Hero principale de la page d'accueil."""
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #1B4332 0%, #2D6A4F 60%, #40916C 100%);
            border-radius: 20px;
            padding: 3rem 3rem 2.5rem 3rem;
            margin-bottom: 2rem;
            position: relative;
            overflow: hidden;
            box-shadow: 0 12px 36px rgba(27, 67, 50, 0.22);
        ">
            <div style="
                position: absolute; top: -50px; right: -50px;
                width: 240px; height: 240px;
                background: rgba(255,255,255,0.05);
                border-radius: 50%;
            "></div>
            <div style="
                position: absolute; bottom: -70px; left: 25%;
                width: 320px; height: 320px;
                background: rgba(212, 168, 67, 0.08);
                border-radius: 50%;
            "></div>
            <div style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 0.5rem;">
                <span style="
                    background: rgba(255,255,255,0.15);
                    color: #FFFFFF;
                    padding: 4px 14px;
                    border-radius: 20px;
                    font-size: 0.78rem;
                    font-weight: 600;
                    letter-spacing: 0.05em;
                    backdrop-filter: blur(4px);
                ">⚡ PLATEFORME INTELLIGENTE DU SAHEL</span>
            </div>
            <h1 style="
                color: #FFFFFF !important;
                font-family: 'Outfit', sans-serif !important;
                font-weight: 900 !important;
                font-size: 2.4rem !important;
                margin-bottom: 0.75rem;
                position: relative;
                line-height: 1.15;
            ">🛰️ VigieSahel</h1>
            <p style="
                color: rgba(255,255,255,0.92);
                font-size: 1.1rem;
                font-weight: 400;
                max-width: 720px;
                line-height: 1.6;
                margin-bottom: 0;
                position: relative;
            ">
                Anticipation des rendements agricoles et prévention proactive des risques épidémiologiques par l'Intelligence Artificielle et la Modélisation Géospatiale.
            </p>
        </div>
    """, unsafe_allow_html=True)


def render_quick_nav():
    """Affiche la barre de navigation rapide."""
    st.markdown("""
        <div style="
            background: #F4F2E9;
            border-radius: 16px;
            padding: 1.5rem 2rem;
            border: 1px solid #E5E2D5;
            box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        ">
            <h3 style="margin-top: 0 !important; color: #1B4332 !important; font-size: 1.05rem !important; margin-bottom: 1rem !important;">
                ⚡ Navigation Rapide & Modules
            </h3>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
                <a href="/Vue_Generale" target="_self" style="text-decoration: none;">
                    <span class="nav-chip" style="background: #FFFFFF; border: 1px solid #E5E2D5; border-radius: 10px; padding: 0.6rem 1.1rem; font-size: 0.88rem; font-weight: 600; color: #1E293B; display: inline-block; transition: all 0.2s;">
                        🌍 Vue Générale
                    </span>
                </a>
                <a href="/Alertes_Sante" target="_self" style="text-decoration: none;">
                    <span class="nav-chip" style="background: #FFFFFF; border: 1px solid #E5E5D5; border-radius: 10px; padding: 0.6rem 1.1rem; font-size: 0.88rem; font-weight: 600; color: #1E293B; display: inline-block; transition: all 0.2s;">
                        🫁 Veille Sanitaire
                    </span>
                </a>
                <a href="/Agriculture" target="_self" style="text-decoration: none;">
                    <span class="nav-chip" style="background: #FFFFFF; border: 1px solid #E5E2D5; border-radius: 10px; padding: 0.6rem 1.1rem; font-size: 0.88rem; font-weight: 600; color: #1E293B; display: inline-block; transition: all 0.2s;">
                        🌾 Agriculture & Semis
                    </span>
                </a>
                <a href="/Modeles" target="_self" style="text-decoration: none;">
                    <span class="nav-chip" style="background: #FFFFFF; border: 1px solid #E5E2D5; border-radius: 10px; padding: 0.6rem 1.1rem; font-size: 0.88rem; font-weight: 600; color: #1E293B; display: inline-block; transition: all 0.2s;">
                        🔬 Modèles & Explicabilité
                    </span>
                </a>
                <a href="/Explorateur" target="_self" style="text-decoration: none;">
                    <span class="nav-chip" style="background: #FFFFFF; border: 1px solid #E5E2D5; border-radius: 10px; padding: 0.6rem 1.1rem; font-size: 0.88rem; font-weight: 600; color: #1E293B; display: inline-block; transition: all 0.2s;">
                        📊 Explorateur de Données
                    </span>
                </a>
            </div>
            <style>
                .nav-chip:hover {
                    background-color: #2D6A4F !important;
                    border-color: #2D6A4F !important;
                    color: #FFFFFF !important;
                    transform: translateY(-2px);
                    box-shadow: 0 4px 12px rgba(45,106,79,0.25);
                }
            </style>
        </div>
    """, unsafe_allow_html=True)


def render_alert_box(title: str, msg: str, color_bg: str, color_border: str, icon: str):
    """Affiche une boîte d'alerte personnalisée."""
    st.markdown(f"""
        <div style="background:{color_bg}; border-left:5px solid {color_border}; padding:1.1rem 1.3rem; border-radius:10px; margin: 0.75rem 0; box-shadow: 0 2px 6px rgba(0,0,0,0.03);">
            <div style="display:flex; align-items:center; gap:0.6rem; margin-bottom:0.35rem;">
                <span style="font-size:1.4rem;">{icon}</span>
                <strong style="color:{color_border}; font-size:1.05rem; font-family:'Outfit', sans-serif;">{title}</strong>
            </div>
            <div style="color:#1E293B; font-size:0.92rem; line-height:1.5;">{msg}</div>
        </div>
    """, unsafe_allow_html=True)
