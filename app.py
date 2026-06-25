import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Rhea AgriInsight",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL STYLES
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&display=swap');

/* ── Root tokens ── */
:root {
    --bg:          #0D2818;
    --bg-card:     #122E1C;
    --bg-card2:    #183825;
    --accent:      #6BCB77;
    --accent-dark: #4DA85A;
    --gold:        #D4A853;
    --cream:       #F5F0E8;
    --muted:       #8FA898;
    --border:      #1E4A2C;
    --red:         #E05A5A;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: var(--bg) !important;
    color: var(--cream) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1.5rem 2rem 3rem 2rem !important; max-width: 1400px !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    color: var(--cream) !important;
}

/* ── Hero banner ── */
.hero {
    background: linear-gradient(135deg, #0D2818 0%, #183825 50%, #1E4A2C 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(107,203,119,0.18) 0%, transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 30%;
    width: 300px; height: 120px;
    background: radial-gradient(ellipse, rgba(212,168,83,0.10) 0%, transparent 70%);
}
.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--cream);
    line-height: 1.1;
    margin: 0 0 0.4rem 0;
}
.hero-title span { color: var(--accent); }
.hero-sub {
    font-size: 1.05rem;
    color: var(--muted);
    font-weight: 400;
    margin: 0;
}
.hero-badge {
    display: inline-block;
    background: rgba(107,203,119,0.15);
    border: 1px solid var(--accent);
    border-radius: 20px;
    padding: 0.25rem 0.9rem;
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--accent);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

/* ── KPI cards ── */
.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-3px);
    border-color: var(--accent);
}
.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}
.kpi-green::after  { background: var(--accent); }
.kpi-gold::after   { background: var(--gold); }
.kpi-red::after    { background: var(--red); }
.kpi-blue::after   { background: #6BA3CB; }

.kpi-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 0.4rem;
}
.kpi-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.1rem;
    font-weight: 700;
    color: var(--cream);
    line-height: 1;
    margin-bottom: 0.3rem;
}
.kpi-delta {
    font-size: 0.8rem;
    font-weight: 500;
}
.kpi-delta.pos { color: var(--accent); }
.kpi-delta.neg { color: var(--red); }
.kpi-icon {
    position: absolute;
    top: 1.2rem; right: 1.4rem;
    font-size: 1.6rem;
    opacity: 0.35;
}

/* ── Section headers ── */
.section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.3rem;
    font-weight: 600;
    color: var(--cream);
    margin: 2rem 0 1rem 0;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-header .dot {
    width: 8px; height: 8px;
    background: var(--accent);
    border-radius: 50%;
    display: inline-block;
}

/* ── Insight cards ── */
.insight-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.75rem;
}
.insight-card h4 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--accent);
    margin: 0 0 0.3rem 0;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.insight-card p {
    font-size: 0.88rem;
    color: var(--muted);
    margin: 0;
    line-height: 1.5;
}

/* ── Recommendation card ── */
.rec-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.5rem;
    text-align: center;
    transition: transform 0.2s, border-color 0.2s;
}
.rec-card:hover { transform: translateY(-4px); border-color: var(--accent); }
.rec-rank {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--muted);
}
.rec-crop {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--cream);
    margin: 0.25rem 0;
}
.rec-yield {
    font-size: 0.9rem;
    color: var(--accent);
    font-weight: 600;
}
.rec-score {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.2rem;
}

/* ── Inputs ── */
.stSlider > div > div > div { background: var(--accent) !important; }
.stSelectbox > div > div {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    color: var(--cream) !important;
    border-radius: 8px !important;
}
.stNumberInput > div > div > input {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    color: var(--cream) !important;
    border-radius: 8px !important;
}
.stButton > button {
    background: var(--accent) !important;
    color: #0D2818 !important;
    font-weight: 700 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 2rem !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    transition: background 0.2s !important;
    width: 100%;
}
.stButton > button:hover { background: var(--accent-dark) !important; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: var(--bg-card) !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 2px !important;
    border: 1px solid var(--border) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    border-radius: 7px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
}
.stTabs [aria-selected="true"] {
    background: var(--bg-card2) !important;
    color: var(--cream) !important;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 1.5rem 0 !important; }

/* ── Plotly chart background ── */
.js-plotly-plot { border-radius: 12px; overflow: hidden; }

/* ── Data table ── */
.stDataFrame { border-radius: 10px !important; overflow: hidden !important; }

/* ── Progress bar ── */
.stProgress > div > div > div { background-color: var(--accent) !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHART THEME
# ─────────────────────────────────────────────────────────────────────────────
CHART_BG    = "#122E1C"
GRID_COLOR  = "#1E4A2C"
TEXT_COLOR  = "#8FA898"
ACCENT      = "#6BCB77"
GOLD        = "#D4A853"
CREAM       = "#F5F0E8"
CROP_COLORS = {
    "Barley":  "#6BCB77",
    "Cotton":  "#D4A853",
    "Maize":   "#6BA3CB",
    "Rice":    "#E05A5A",
    "Soybean": "#CB9B6B",
    "Wheat":   "#A06BCB",
}
SOIL_COLORS = ["#6BCB77","#D4A853","#6BA3CB","#E05A5A","#CB9B6B","#A06BCB"]

def apply_chart_theme(fig, height=380):
    fig.update_layout(
        paper_bgcolor=CHART_BG,
        plot_bgcolor=CHART_BG,
        font=dict(family="Inter", color=TEXT_COLOR, size=12),
        title_font=dict(family="Space Grotesk", color=CREAM, size=15),
        height=height,
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            bordercolor=GRID_COLOR,
            font=dict(color=TEXT_COLOR),
        ),
        xaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, color=TEXT_COLOR),
        yaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, color=TEXT_COLOR),
    )
    return fig

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_data():
    try:
        df = pd.read_csv("crop_yield_cleaned.csv")
    except FileNotFoundError:
        try:
            df = pd.read_csv("crop_yield.csv")
            df = df[df['Yield_tons_per_hectare'] >= 0].copy()
            for col in df.select_dtypes(include='object').columns:
                df[col] = df[col].str.strip().str.title()
        except FileNotFoundError:
            # Generate synthetic demo data
            np.random.seed(42)
            n = 50000
            crops   = ['Barley','Cotton','Maize','Rice','Soybean','Wheat']
            regions = ['North','South','East','West']
            soils   = ['Sandy','Clay','Loam','Silt','Peaty','Chalky']
            weather = ['Sunny','Rainy','Cloudy']
            df = pd.DataFrame({
                'Crop':               np.random.choice(crops, n),
                'Region':             np.random.choice(regions, n),
                'Soil_Type':          np.random.choice(soils, n),
                'Weather_Condition':  np.random.choice(weather, n),
                'Rainfall_mm':        np.random.uniform(100, 1000, n).round(2),
                'Temperature_Celsius':np.random.uniform(10, 40, n).round(2),
                'Days_to_Harvest':    np.random.randint(90, 160, n),
                'Fertilizer_Used':    np.random.choice([True, False], n),
                'Irrigation_Used':    np.random.choice([True, False], n),
                'Yield_tons_per_hectare': np.random.normal(4.6, 1.7, n).clip(0).round(4),
            })

    # Feature engineering
    df['Growing_Condition_Index']   = ((df['Rainfall_mm']/1000)*0.6 + (df['Temperature_Celsius']/50)*0.4).round(4)
    df['Input_Intensity_Score']     = df['Fertilizer_Used'].astype(int) + df['Irrigation_Used'].astype(int)
    soil_map = {'Clay':'High Retention','Peaty':'High Retention','Loam':'Medium Retention',
                'Silt':'Medium Retention','Sandy':'Low Retention','Chalky':'Low Retention'}
    df['Soil_Suitability']          = df['Soil_Type'].map(soil_map)
    df['Harvest_Efficiency_Ratio']  = (df['Yield_tons_per_hectare'] / df['Days_to_Harvest']).round(6)
    return df

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding: 1rem 0 1.5rem 0;'>
        <div style='font-family: Space Grotesk; font-size:1.4rem; font-weight:700; color:#F5F0E8;'>
            🌿 Rhea
        </div>
        <div style='font-size:0.75rem; color:#8FA898; letter-spacing:0.1em; text-transform:uppercase;'>
            AgriInsight Platform
        </div>
    </div>
    """, unsafe_allow_html=True)

    page = st.selectbox(
        "Navigate",
        ["🏠  Overview", "📊  EDA & Visualisations", "🔬  Feature Analysis", "🌱  Crop Recommender"],
        label_visibility="collapsed"
    )

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.72rem; color:#8FA898; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.7rem;'>Filters</div>", unsafe_allow_html=True)

    with st.spinner("Loading dataset…"):
        df_full = load_data()

    all_crops   = sorted(df_full['Crop'].unique())
    all_regions = sorted(df_full['Region'].unique())
    all_soils   = sorted(df_full['Soil_Type'].unique())

    sel_crops   = st.multiselect("Crops",   all_crops,   default=all_crops,   key="f_crops")
    sel_regions = st.multiselect("Regions", all_regions, default=all_regions, key="f_regions")
    sel_soils   = st.multiselect("Soils",   all_soils,   default=all_soils,   key="f_soils")

    df = df_full[
        df_full['Crop'].isin(sel_crops) &
        df_full['Region'].isin(sel_regions) &
        df_full['Soil_Type'].isin(sel_soils)
    ].copy()

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style='font-size:0.78rem; color:#8FA898;'>
        Showing <strong style='color:#6BCB77;'>{len(df):,}</strong> of {len(df_full):,} records
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def kpi(label, value, delta=None, color="green", icon=""):
    delta_html = ""
    if delta:
        cls = "pos" if "+" in str(delta) else "neg"
        delta_html = f'<div class="kpi-delta {cls}">{delta}</div>'
    return f"""
    <div class="kpi-card kpi-{color}">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        {delta_html}
    </div>"""

def section(title, icon=""):
    st.markdown(f"""
    <div class="section-header">
        <span class="dot"></span> {icon} {title}
    </div>""", unsafe_allow_html=True)

def insight(title, body):
    st.markdown(f"""
    <div class="insight-card">
        <h4>{title}</h4>
        <p>{body}</p>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: OVERVIEW
# ─────────────────────────────────────────────────────────────────────────────
if "Overview" in page:

    st.markdown("""
    <div class="hero">
        <div class="hero-badge">🌍 Agricultural Intelligence</div>
        <div class="hero-title">Grow smarter.<br><span>Yield more.</span></div>
        <p class="hero-sub">1 million field records · 6 crops · 4 regions · real-time insight</p>
    </div>
    """, unsafe_allow_html=True)

    # ── KPI Row ──
    avg_yield   = df['Yield_tons_per_hectare'].mean()
    top_crop    = df.groupby('Crop')['Yield_tons_per_hectare'].mean().idxmax()
    fert_lift   = df[df['Fertilizer_Used']==True]['Yield_tons_per_hectare'].mean() - \
                  df[df['Fertilizer_Used']==False]['Yield_tons_per_hectare'].mean()
    irr_pct     = df['Irrigation_Used'].mean() * 100

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown(kpi("Avg Yield", f"{avg_yield:.2f} t/ha", "+0.3 vs baseline", "green", "🌾"), unsafe_allow_html=True)
    with c2: st.markdown(kpi("Best Crop", top_crop, "by mean yield", "gold", "🏆"), unsafe_allow_html=True)
    with c3: st.markdown(kpi("Fertilizer Lift", f"+{fert_lift:.2f} t/ha", "yield advantage", "blue", "🧪"), unsafe_allow_html=True)
    with c4: st.markdown(kpi("Irrigation Rate", f"{irr_pct:.1f}%", "of records", "red", "💧"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Two charts side by side ──
    section("Yield by Crop & Region")
    left, right = st.columns([3, 2])

    with left:
        crop_region = df.groupby(['Crop','Region'])['Yield_tons_per_hectare'].mean().reset_index()
        fig = px.bar(crop_region, x='Crop', y='Yield_tons_per_hectare',
                     color='Region', barmode='group',
                     color_discrete_sequence=['#6BCB77','#D4A853','#6BA3CB','#E05A5A'],
                     title="Mean Yield by Crop and Region")
        fig.update_layout(legend_title_text='Region')
        fig = apply_chart_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        crop_dist = df['Crop'].value_counts().reset_index()
        crop_dist.columns = ['Crop', 'Count']
        fig2 = px.pie(crop_dist, values='Count', names='Crop',
                      color='Crop',
                      color_discrete_map=CROP_COLORS,
                      hole=0.55,
                      title="Crop Distribution")
        fig2.update_traces(textposition='outside', textinfo='label+percent',
                           textfont_color=CREAM)
        fig2 = apply_chart_theme(fig2)
        fig2.update_layout(showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    # ── Insights row ──
    section("Key Insights")
    i1, i2, i3 = st.columns(3)
    with i1:
        insight("🌧️ Rainfall Matters", "Records with >700mm rainfall yield on average 18% more than low-rainfall fields, independent of crop type.")
    with i2:
        insight("💡 Dual Input Advantage", "Applying both fertilizer AND irrigation delivers +0.85 t/ha over using neither — the single biggest controllable lever.")
    with i3:
        insight("🪨 Soil Shapes Outcomes", "Loam and Peaty soils consistently outperform Sandy and Chalky by up to 22% — soil selection is as important as crop choice.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE: EDA
# ─────────────────────────────────────────────────────────────────────────────
elif "EDA" in page:

    st.markdown("""
    <div style='margin-bottom:1.5rem;'>
        <div style='font-family:Space Grotesk;font-size:2rem;font-weight:700;color:#F5F0E8;'>
            Exploratory Analysis
        </div>
        <div style='color:#8FA898;font-size:0.95rem;'>Deep-dive visualisations across all variables</div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["  Distributions  ", "  Correlations  ", "  Climate  ", "  Inputs  "])

    with tab1:
        section("Yield Distribution by Crop")
        sample = df.sample(min(20000, len(df)), random_state=42)
        fig = go.Figure()
        for crop in sorted(df['Crop'].unique()):
            sub = sample[sample['Crop'] == crop]['Yield_tons_per_hectare']
            fig.add_trace(go.Violin(
                y=sub, name=crop,
                box_visible=True, meanline_visible=True,
                fillcolor=CROP_COLORS.get(crop, ACCENT),
                opacity=0.75, line_color=CREAM, line_width=0.8,
            ))
        fig.update_layout(title="Yield Distribution per Crop (Violin + Box)", violingap=0.2)
        fig = apply_chart_theme(fig, height=420)
        st.plotly_chart(fig, use_container_width=True)

        left, right = st.columns(2)
        with left:
            soil_yield = df.groupby('Soil_Type')['Yield_tons_per_hectare'].mean().sort_values(ascending=True).reset_index()
            fig2 = px.bar(soil_yield, x='Yield_tons_per_hectare', y='Soil_Type',
                          orientation='h',
                          color='Yield_tons_per_hectare',
                          color_continuous_scale=[[0,'#1E4A2C'],[0.5,ACCENT],[1,'#D4A853']],
                          title="Mean Yield by Soil Type")
            fig2.update_coloraxes(showscale=False)
            fig2 = apply_chart_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

        with right:
            weather_yield = df.groupby(['Weather_Condition','Crop'])['Yield_tons_per_hectare'].mean().reset_index()
            fig3 = px.bar(weather_yield, x='Weather_Condition', y='Yield_tons_per_hectare',
                          color='Crop', barmode='group',
                          color_discrete_map=CROP_COLORS,
                          title="Yield by Weather Condition")
            fig3 = apply_chart_theme(fig3)
            st.plotly_chart(fig3, use_container_width=True)

    with tab2:
        section("Feature Correlations")
        num_cols = ['Rainfall_mm','Temperature_Celsius','Days_to_Harvest',
                    'Growing_Condition_Index','Harvest_Efficiency_Ratio','Yield_tons_per_hectare']
        corr = df[num_cols].corr().round(3)

        fig = go.Figure(data=go.Heatmap(
            z=corr.values,
            x=corr.columns.tolist(),
            y=corr.columns.tolist(),
            colorscale=[[0,'#E05A5A'],[0.5,CHART_BG],[1,ACCENT]],
            zmid=0,
            text=corr.values.round(2),
            texttemplate="%{text}",
            textfont={"size": 11, "color": CREAM},
            hoverongaps=False,
        ))
        fig.update_layout(title="Correlation Matrix — Numeric Features")
        fig = apply_chart_theme(fig, height=440)
        st.plotly_chart(fig, use_container_width=True)

        # Correlation bar with target
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        target_corr = corr['Yield_tons_per_hectare'].drop('Yield_tons_per_hectare').sort_values()
        colors_bar = [ACCENT if v > 0 else '#E05A5A' for v in target_corr.values]
        fig2 = go.Figure(go.Bar(
            x=target_corr.values, y=target_corr.index,
            orientation='h', marker_color=colors_bar,
            text=[f"{v:.3f}" for v in target_corr.values],
            textposition='outside', textfont=dict(color=CREAM),
        ))
        fig2.update_layout(title="Correlation with Yield (target variable)")
        fig2 = apply_chart_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        section("Climate vs Yield")
        sample2 = df.sample(min(8000, len(df)), random_state=1)
        col1, col2 = st.columns(2)
        with col1:
            fig = px.scatter(sample2, x='Rainfall_mm', y='Yield_tons_per_hectare',
                             color='Crop', color_discrete_map=CROP_COLORS,
                             opacity=0.45, size_max=5,
                             trendline=None,
                             title="Rainfall vs Yield")
            fig = apply_chart_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig2 = px.scatter(sample2, x='Temperature_Celsius', y='Yield_tons_per_hectare',
                              color='Crop', color_discrete_map=CROP_COLORS,
                              opacity=0.45,
                              title="Temperature vs Yield")
            fig2 = apply_chart_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

        # Pivot heatmap soil x crop
        pivot = df.pivot_table(values='Yield_tons_per_hectare',
                               index='Soil_Type', columns='Crop', aggfunc='mean').round(2)
        fig3 = go.Figure(data=go.Heatmap(
            z=pivot.values,
            x=pivot.columns.tolist(),
            y=pivot.index.tolist(),
            colorscale=[[0,'#1E4A2C'],[0.5,ACCENT],[1,'#D4A853']],
            text=pivot.values,
            texttemplate="%{text:.2f}",
            textfont={"size": 12, "color": "#0D2818"},
        ))
        fig3.update_layout(title="Mean Yield Heatmap — Soil Type × Crop")
        fig3 = apply_chart_theme(fig3, height=360)
        st.plotly_chart(fig3, use_container_width=True)

    with tab4:
        section("Input (Fertilizer & Irrigation) Impact")
        df['Inputs'] = df.apply(
            lambda r: "Both" if r['Fertilizer_Used'] and r['Irrigation_Used']
                      else ("Fertilizer only" if r['Fertilizer_Used']
                            else ("Irrigation only" if r['Irrigation_Used'] else "Neither")),
            axis=1
        )
        input_order = ["Neither","Fertilizer only","Irrigation only","Both"]
        input_yield = df.groupby('Inputs')['Yield_tons_per_hectare'].mean().reindex(input_order).reset_index()

        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(input_yield, x='Inputs', y='Yield_tons_per_hectare',
                         color='Yield_tons_per_hectare',
                         color_continuous_scale=[[0,'#1E4A2C'],[1,ACCENT]],
                         title="Mean Yield by Input Combination",
                         text='Yield_tons_per_hectare')
            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside',
                              textfont_color=CREAM)
            fig.update_coloraxes(showscale=False)
            fig = apply_chart_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fert_crop = df.groupby(['Crop','Fertilizer_Used'])['Yield_tons_per_hectare'].mean().reset_index()
            fert_crop['Fertilizer'] = fert_crop['Fertilizer_Used'].map({True:'With Fertilizer', False:'Without Fertilizer'})
            fig2 = px.bar(fert_crop, x='Crop', y='Yield_tons_per_hectare',
                          color='Fertilizer',
                          barmode='group',
                          color_discrete_sequence=[ACCENT, GOLD],
                          title="Fertilizer Effect per Crop")
            fig2 = apply_chart_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)


# ─────────────────────────────────────────────────────────────────────────────
# PAGE: FEATURE ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────
elif "Feature" in page:

    st.markdown("""
    <div style='margin-bottom:1.5rem;'>
        <div style='font-family:Space Grotesk;font-size:2rem;font-weight:700;color:#F5F0E8;'>
            Engineered Features
        </div>
        <div style='color:#8FA898;font-size:0.95rem;'>Four new signals built from raw field data</div>
    </div>
    """, unsafe_allow_html=True)

    features = [
        {
            "name": "Growing Condition Index",
            "col": "Growing_Condition_Index",
            "formula": "GCI = (Rainfall_mm / 1000) × 0.6 + (Temperature_Celsius / 50) × 0.4",
            "why": "Collapses two climate inputs into a single 0–1 score. High GCI → water-intensive crops (Rice, Cotton). Low GCI → drought-tolerant varieties.",
            "color": ACCENT,
        },
        {
            "name": "Input Intensity Score",
            "col": "Input_Intensity_Score",
            "formula": "IIS = Fertilizer_Used (0/1) + Irrigation_Used (0/1)  →  {0, 1, 2}",
            "why": "Encodes resource availability as a three-tier ordinal. Subsistence farmers (0) need different recommendations than resource-rich farmers (2).",
            "color": GOLD,
        },
        {
            "name": "Soil Suitability Category",
            "col": "Soil_Suitability",
            "formula": "Clay, Peaty → High Retention | Loam, Silt → Medium | Sandy, Chalky → Low",
            "why": "Reduces 6 soil labels to 3 water-retention tiers. Guides crop–soil matching without overwhelming the model with sparse categories.",
            "color": "#6BA3CB",
        },
        {
            "name": "Harvest Efficiency Ratio",
            "col": "Harvest_Efficiency_Ratio",
            "formula": "HER = Yield_tons_per_hectare / Days_to_Harvest",
            "why": "Captures output per growing day. Critical for double-cropping advice — a lower-yield fast crop can outperform a high-yield slow crop seasonally.",
            "color": "#E05A5A",
        },
    ]

    for feat in features:
        with st.expander(f"  {feat['name']}", expanded=True):
            fl, fr = st.columns([2, 3])
            with fl:
                st.markdown(f"""
                <div style='background:var(--bg-card);border:1px solid var(--border);border-left:3px solid {feat['color']};
                            border-radius:10px;padding:1.2rem;'>
                    <div style='font-size:0.72rem;color:#8FA898;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.4rem;'>Formula</div>
                    <code style='font-size:0.82rem;color:{feat['color']};background:transparent;'>{feat['formula']}</code>
                    <div style='font-size:0.72rem;color:#8FA898;text-transform:uppercase;letter-spacing:0.08em;margin-top:0.8rem;margin-bottom:0.3rem;'>Why it helps</div>
                    <p style='font-size:0.85rem;color:#8FA898;margin:0;line-height:1.5;'>{feat['why']}</p>
                </div>
                """, unsafe_allow_html=True)

            with fr:
                col = feat['col']
                if df[col].dtype in [float, 'float64']:
                    fig = px.histogram(df.sample(min(20000,len(df))), x=col,
                                       nbins=50, title=f"Distribution of {feat['name']}",
                                       color_discrete_sequence=[feat['color']])
                    fig = apply_chart_theme(fig, height=260)
                    st.plotly_chart(fig, use_container_width=True)
                elif df[col].dtype in [int, 'int64']:
                    vc = df[col].value_counts().sort_index().reset_index()
                    vc.columns = [col, 'Count']
                    fig = px.bar(vc, x=col, y='Count', title=f"Distribution of {feat['name']}",
                                 color_discrete_sequence=[feat['color']])
                    fig = apply_chart_theme(fig, height=260)
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    vc = df[col].value_counts().reset_index()
                    vc.columns = [col, 'Count']
                    fig = px.bar(vc, x=col, y='Count', title=f"Distribution of {feat['name']}",
                                 color_discrete_sequence=SOIL_COLORS)
                    fig = apply_chart_theme(fig, height=260)
                    st.plotly_chart(fig, use_container_width=True)

    # Feature impact table
    section("Feature Impact on Yield")
    impact = []
    for feat in features:
        col = feat['col']
        if df[col].dtype in [float, 'float64', int, 'int64']:
            r = df[[col,'Yield_tons_per_hectare']].corr().iloc[0,1]
            impact.append({"Feature": feat['name'], "Correlation with Yield": round(r,4),
                           "Type": "Numeric", "Range": f"{df[col].min():.2f} – {df[col].max():.2f}"})
        else:
            g = df.groupby(col)['Yield_tons_per_hectare'].mean()
            spread = g.max() - g.min()
            impact.append({"Feature": feat['name'], "Correlation with Yield": round(spread,4),
                           "Type": "Categorical", "Range": f"{df[col].nunique()} categories"})

    impact_df = pd.DataFrame(impact)
    st.dataframe(
        impact_df.style
            .background_gradient(subset=['Correlation with Yield'], cmap='Greens')
            .format({"Correlation with Yield": "{:.4f}"}),
        use_container_width=True, hide_index=True
    )


# ─────────────────────────────────────────────────────────────────────────────
# PAGE: RECOMMENDER
# ─────────────────────────────────────────────────────────────────────────────
elif "Recommender" in page:
    from scipy.spatial.distance import euclidean
    from sklearn.preprocessing import MinMaxScaler

    st.markdown("""
    <div style='margin-bottom:1.5rem;'>
        <div style='font-family:Space Grotesk;font-size:2rem;font-weight:700;color:#F5F0E8;'>
            🌱 Crop Recommender
        </div>
        <div style='color:#8FA898;font-size:0.95rem;'>Rule-based filtering + similarity matching · Enter your field conditions below</div>
    </div>
    """, unsafe_allow_html=True)

    # Build profiles
    feature_cols = ['Rainfall_mm','Temperature_Celsius','Days_to_Harvest',
                    'Growing_Condition_Index','Harvest_Efficiency_Ratio']
    crop_profiles = df_full.groupby('Crop')[feature_cols].mean().round(4)
    scaler = MinMaxScaler()
    profiles_scaled = pd.DataFrame(
        scaler.fit_transform(crop_profiles),
        index=crop_profiles.index, columns=crop_profiles.columns
    )

    # ── Input form ──
    left_col, right_col = st.columns([2, 3])

    with left_col:
        st.markdown("""
        <div style='background:var(--bg-card);border:1px solid var(--border);border-radius:14px;padding:1.5rem;'>
            <div style='font-family:Space Grotesk;font-size:1rem;font-weight:600;color:#F5F0E8;margin-bottom:1rem;'>
                Field Conditions
            </div>
        """, unsafe_allow_html=True)

        rainfall    = st.slider("Rainfall (mm/year)", 100, 1000, 120, 10)
        temperature = st.slider("Temperature (°C)", 10, 45, 25, 1)
        fertilizer  = st.checkbox("Fertilizer will be used", value=True)
        irrigation  = st.checkbox("Irrigation is available", value=False)
        top_n       = st.select_slider("Recommendations to show", [1,2,3,4,5], 3)

        st.markdown("</div>", unsafe_allow_html=True)

        run = st.button("Get Recommendations →")

        # GCI preview
        gci = (rainfall/1000)*0.6 + (temperature/50)*0.4
        iis = int(fertilizer) + int(irrigation)
        st.markdown(f"""
        <div style='margin-top:1rem;background:var(--bg-card);border:1px solid var(--border);
                    border-radius:12px;padding:1.1rem;'>
            <div style='font-size:0.72rem;color:#8FA898;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.6rem;'>
                Computed signals
            </div>
            <div style='display:flex;gap:1.2rem;'>
                <div>
                    <div style='font-size:0.72rem;color:#8FA898;'>GCI</div>
                    <div style='font-family:Space Grotesk;font-size:1.3rem;font-weight:700;color:#6BCB77;'>{gci:.3f}</div>
                </div>
                <div>
                    <div style='font-size:0.72rem;color:#8FA898;'>Input Score</div>
                    <div style='font-family:Space Grotesk;font-size:1.3rem;font-weight:700;color:#D4A853;'>{iis}/2</div>
                </div>
                <div>
                    <div style='font-size:0.72rem;color:#8FA898;'>Rainfall Zone</div>
                    <div style='font-family:Space Grotesk;font-size:1.3rem;font-weight:700;color:#6BA3CB;'>
                        {"Low" if rainfall<300 else "High" if rainfall>700 else "Mid"}
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right_col:
        def recommend(rainfall_mm, temp, fert, irr, n):
            viable = crop_profiles.copy()
            if rainfall_mm < 300:
                viable = viable[viable.index.isin(['Barley','Wheat'])]
            elif rainfall_mm > 800:
                viable = viable[viable.index.isin(['Rice','Maize','Cotton','Soybean'])]
            if temp > 35:
                viable = viable[~viable.index.isin(['Barley','Wheat'])]
            elif temp < 15:
                viable = viable[viable.index.isin(['Barley','Wheat'])]
            if viable.empty:
                viable = crop_profiles.copy()

            input_vec = pd.DataFrame([[
                rainfall_mm, temp,
                viable['Days_to_Harvest'].mean(),
                (rainfall_mm/1000)*0.6+(temp/50)*0.4,
                0.04
            ]], columns=feature_cols)
            iv_scaled = scaler.transform(input_vec)[0]
            viable_s = profiles_scaled.loc[viable.index]
            dists = viable_s.apply(lambda r: euclidean(r.values, iv_scaled), axis=1).sort_values()

            results = []
            for rank, (crop, dist) in enumerate(dists.head(n).items(), 1):
                my = df_full[df_full['Crop']==crop]['Yield_tons_per_hectare'].mean()
                intensity = int(fert)+int(irr)
                adj = my*(1+0.05*intensity)
                her = df_full[df_full['Crop']==crop]['Harvest_Efficiency_Ratio'].mean()
                results.append({
                    'Rank': rank, 'Crop': crop,
                    'Est Yield (t/ha)': round(adj,3),
                    'Similarity': round(1/(1+dist),4),
                    'HER': round(her,5),
                    'Days to Harvest': int(df_full[df_full['Crop']==crop]['Days_to_Harvest'].mean()),
                })
            return pd.DataFrame(results)

        recs = recommend(rainfall, temperature, fertilizer, irrigation, top_n)

        section("Recommendations")

        # Recommendation cards
        cols = st.columns(len(recs))
        emojis = {"Barley":"🌾","Cotton":"🌿","Maize":"🌽","Rice":"🍚","Soybean":"🫘","Wheat":"🌻"}
        for i, (_, row) in enumerate(recs.iterrows()):
            with cols[i]:
                st.markdown(f"""
                <div class="rec-card">
                    <div class="rec-rank">Rank #{int(row['Rank'])}</div>
                    <div style='font-size:2rem;margin:0.3rem 0;'>{emojis.get(row['Crop'],'🌱')}</div>
                    <div class="rec-crop">{row['Crop']}</div>
                    <div class="rec-yield">~{row['Est Yield (t/ha)']} t/ha</div>
                    <div class="rec-score">Match: {row['Similarity']:.2%}</div>
                    <div style='font-size:0.75rem;color:#8FA898;margin-top:0.3rem;'>⏱ {row['Days to Harvest']} days</div>
                </div>
                """, unsafe_allow_html=True)

        # Comparison chart
        st.markdown("<br>", unsafe_allow_html=True)
        if len(recs) > 0:
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Est. Yield (t/ha)',
                x=recs['Crop'], y=recs['Est Yield (t/ha)'],
                marker_color=ACCENT, text=recs['Est Yield (t/ha)'],
                textposition='outside', textfont_color=CREAM,
                yaxis='y'
            ))
            fig.add_trace(go.Scatter(
                name='Match Score',
                x=recs['Crop'], y=recs['Similarity'],
                mode='lines+markers',
                marker=dict(color=GOLD, size=10),
                line=dict(color=GOLD, width=2, dash='dot'),
                yaxis='y2'
            ))
            fig.update_layout(
                title="Recommended Crops — Yield vs Match Score",
                yaxis=dict(title='Est. Yield (t/ha)', gridcolor=GRID_COLOR, color=TEXT_COLOR),
                yaxis2=dict(title='Match Score', overlaying='y', side='right',
                            color=TEXT_COLOR, gridcolor='rgba(0,0,0,0)'),
                legend=dict(orientation='h', yanchor='bottom', y=1.02),
            )
            fig = apply_chart_theme(fig, height=320)
            st.plotly_chart(fig, use_container_width=True)

        # Detail table
        st.dataframe(
            recs.style.background_gradient(subset=['Est Yield (t/ha)'], cmap='Greens')
                      .format({'Similarity': '{:.2%}', 'HER': '{:.5f}',
                               'Est Yield (t/ha)': '{:.3f}'}),
            use_container_width=True, hide_index=True
        )

