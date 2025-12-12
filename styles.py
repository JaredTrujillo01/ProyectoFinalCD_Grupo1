# CSS Principal - Extracted from app.py
MAIN_STYLE = """
<style>
    :root {
        /* 🎨 PALETA DE COLORES MODERNA (Material + Pastel Pro) */
        --primary: #246bfd;      /* Azul vivo */
        --primary-light: #e7efff;

        --secondary: #ff7d4f;    /* Naranja moderno */
        --success: #3ecf8e;      /* Verde vibrante */
        --danger: #ff4d4f;       /* Rojo profesional */
        --warning: #ffcc00;      /* Amarillo */
        --info: #12c8e5;         /* Cyan vivo */

        /* Colores neutros */
        --dark: #1f2d3d;
        --text: #2e3a45;
        --muted: #6c7a89;
        --light: #ffffff;
        --light-grey: #f4f6f8;
        --border: #d6d9df;

        /* Fondo general */
        --bg: #eef2f7;

        /* Acentos */
        --accent: #edf4ff;
        --card-bg: #ffffff;

        /* Tipografía */
        --font-base: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif;
    }

    html, body, .stApp {
        font-family: var(--font-base);
        background: var(--bg);
        margin: 0;
        padding: 0;
        color: var(--text);
        font-size: 19px; /* 📌  AUMENTADO para mejor lectura */
        line-height: 1.85;
    }

    /* ==================================================================
       HEADER
       ================================================================== */
    .main-header {
        background: var(--light);
        padding: 3.2rem 2.4rem;
        border-radius: 16px;
        border: 1px solid var(--border);
        box-shadow: 0 12px 40px rgba(0,0,0,0.07);
        margin-bottom: 2.2rem;
    }

    .main-header h1 {
        font-size: 44px;
        font-weight: 800;
        margin: 0;
        color: var(--primary);
        text-align: center;
        letter-spacing: -0.6px;
    }

    .main-header p {
        margin-top: 14px;
        font-size: 20px;
        color: var(--muted);
        text-align: center;
        max-width: 780px;
        margin-left: auto;
        margin-right: auto;
    }

    /* ==================================================================
       CARDS
       ================================================================== */
    .card {
        background: var(--light);
        padding: 2.4rem;
        border-radius: 16px;
        border: 1px solid var(--border);
        box-shadow: 0 6px 22px rgba(0,0,0,0.06);
        margin: 1.7rem 0;
        transition: all 0.25s ease;
        border-left: 6px solid var(--primary);
    }

    .card:hover {
        transform: translateY(-4px);
        background: var(--primary-light);
        box-shadow: 0 14px 30px rgba(0,0,0,0.1);
    }

    .card h3 {
        font-size: 28px;
        font-weight: 700;
        color: var(--primary);
        margin-bottom: 16px;
    }

    .card p {
        font-size: 19px;
        color: var(--text);
        opacity: 0.9;
    }

    /* ==================================================================
       METRICS
       ================================================================== */
    .metric-card {
        background: linear-gradient(135deg, var(--primary), var(--info));
        color: white;
        padding: 1.8rem;
        border-radius: 16px;
        text-align: center;
        font-weight: 700;
        font-size: 24px;
        box-shadow: 0 10px 25px rgba(36,107,253,0.25);
    }

    /* ==================================================================
       RISK BANNERS
       ================================================================== */
    .risk-high, .risk-low {
        padding: 2.5rem;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 2rem;
        color: white;
        font-size: 22px;
        box-shadow: 0 12px 26px rgba(0,0,0,0.15);
    }

    .risk-high {
        background: linear-gradient(135deg, var(--danger), #ff8082);
        border-left: 10px solid #8b0000;
    }

    .risk-low {
        background: linear-gradient(135deg, var(--success), #96f2b6);
        border-left: 10px solid #1e7f55;
    }

    .risk-high h2, .risk-low h2 {
        font-size: 34px;
        font-weight: 800;
        margin: 0;
        letter-spacing: 1px;
    }

    /* ==================================================================
       BUTTONS
       ================================================================== */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary), var(--info));
        border: none;
        color: white;
        font-size: 19px;
        padding: 1rem 2.6rem;
        border-radius: 12px;
        font-weight: 700;
        cursor: pointer;
        transition: 0.25s ease;
        box-shadow: 0 10px 24px rgba(36,107,253,0.22);
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 14px 34px rgba(36,107,253,0.32);
    }

    /* ==================================================================
       SIDEBAR
       ================================================================== */
    .sidebar .sidebar-content {
        padding: 2rem;
        border-radius: 16px;
        background: var(--light);
        border: 1px solid var(--border);
        box-shadow: 0 8px 22px rgba(0,0,0,0.08);
    }

    .sidebar h2 {
        font-size: 28px;
        font-weight: 800;
        color: var(--primary);
        margin-bottom: 15px;
        border-bottom: 3px solid var(--primary);
        padding-bottom: 12px;
    }

    .sidebar p {
        font-size: 18px;
        color: var(--text);
        opacity: 0.85;
    }

    /* ==================================================================
       FORM FIELDS (MEGAMODERN)
       ================================================================== */
    input, textarea, select {
        font-size: 19px !important;
        padding: 15px !important;
        border-radius: 12px !important;
        background: var(--light) !important;
        border: 2px solid var(--border) !important;
        transition: 0.25s ease;
    }

    input:focus, textarea:focus, select:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 12px rgba(36,107,253,0.28) !important;
    }

    label {
        font-size: 19px !important;
        font-weight: 600 !important;
        color: var(--dark) !important;
        margin-bottom: 8px !important;
    }

    /* ==================================================================
       DATAFRAMES
       ================================================================== */
    .stDataFrame {
        border-radius: 14px;
        box-shadow: 0 6px 24px rgba(0, 0, 0, 0.1);
        overflow: hidden;
    }

    thead {
        background: var(--primary);
        color: white;
        font-size: 19px;
        font-weight: 700;
    }

    tbody tr:nth-child(even) {
        background: var(--primary-light);
    }

    /* ==================================================================
       FORM SECTION STYLES
       ================================================================== */
    .form-banner {
        background: linear-gradient(90deg, var(--info), rgba(18,200,229,0.9));
        color: white;
        padding: 16px;
        border-radius: 10px;
        margin-bottom: 22px;
        box-shadow: 0 8px 26px rgba(18,200,229,0.12);
    }

    .form-section {
        background: var(--light);
        padding: 14px;
        border-radius: 10px;
        border-left: 6px solid var(--primary);
        margin-bottom: 16px;
        color: var(--dark);
        box-shadow: 0 6px 18px rgba(0,0,0,0.04);
    }

    .form-section.primary { border-left-color: var(--primary); background: linear-gradient(180deg, rgba(36,107,253,0.03), transparent); }
    .form-section.info { border-left-color: var(--info); background: linear-gradient(180deg, rgba(18,200,229,0.03), transparent); }
    .form-section.secondary { border-left-color: var(--secondary); background: linear-gradient(180deg, rgba(255,125,79,0.03), transparent); }
    .form-section.success { border-left-color: var(--success); background: linear-gradient(180deg, rgba(62,207,142,0.03), transparent); }

    .form-section h4 { margin: 0; color: var(--dark); font-size: 22px; font-weight: 800; }

    /* Aumentar tamaño del encabezado del banner del formulario */
    .form-banner h3 { font-size: 24px; font-weight: 800; margin: 0; }

    /* Forzar color legible en inputs generados por Streamlit */
    .stTextInput input, .stNumberInput input, .stTextArea textarea, .stSelectbox select, input, textarea, select {
        color: var(--dark) !important;
        background: var(--light) !important;
        border-color: var(--border) !important;
    }

    label, .stLabel {
        color: var(--dark) !important;
        font-weight: 600 !important;
    }

    /* ==================================================================
       TABS
       ================================================================== */
    button[role="tab"] {
        font-size: 18px;
        font-weight: 600;
        padding: 16px 28px !important;
        border-radius: 12px !important;
        transition: 0.25s ease;
    }

    button[role="tab"]:hover {
        background: var(--primary-light);
    }

    /* ==================================================================
       MARKDOWN HEADINGS
       ================================================================== */
    .stMarkdown h1 {
        font-size: 40px;
        font-weight: 800;
        text-align: center;
        color: var(--primary);
        padding-bottom: 18px;
        margin-bottom: 26px;
        border-bottom: 3px solid var(--primary);
    }

    .stMarkdown h2 {
        font-size: 32px;
        font-weight: 700;
        color: var(--primary);
        margin-bottom: 18px;
    }

    .stMarkdown h3 {
        font-size: 26px;
        font-weight: 700;
        color: var(--info);
        margin-bottom: 10px;
    }
    
    /* ==================================================================
       MÉTRICAS - CLASES ADICIONALES PARA TARJETAS BONITAS
       ================================================================== */
    .fancy-metric {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 1.6rem;
        border-radius: 14px;
        color: white;
        min-height: 140px;
        transition: transform 0.28s ease, box-shadow 0.28s ease;
    }

    .fancy-metric:hover {
        transform: translateY(-6px);
        box-shadow: 0 18px 40px rgba(0,0,0,0.12);
    }

    .fancy-metric .label {
        font-size: 12px;
        font-weight: 700;
        opacity: 0.95;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .fancy-metric .value {
        font-size: 44px;
        font-weight: 900;
        margin-top: 6px;
        line-height: 1;
    }

    .fancy-metric .sub {
        font-size: 12px;
        opacity: 0.9;
        margin-top: 8px;
    }

    .metric-grid { display: flex; gap: 18px; }

    .sparkline { width: 100%; height: 44px; margin-top: 8px; }
</style>
"""

def load_styles(streamlit_obj):
    """
    Carga todos los estilos en la aplicación Streamlit
    
    Uso:
        import styles
        styles.load_styles(st)
    """
    streamlit_obj.markdown(MAIN_STYLE, unsafe_allow_html=True)
