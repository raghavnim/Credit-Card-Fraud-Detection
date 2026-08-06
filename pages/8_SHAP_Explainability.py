import streamlit as st

st.set_page_config(
    page_title="SHAP Explainability",
    page_icon="🔎",
    layout="wide",
)

st.markdown(
    """
    <style>
    .shap-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem;
        margin-bottom: 1rem;
    }
    .shap-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .shap-subtitle {
        color: #4a6076;
        margin-bottom: 0;
    }
    .metric-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .metric-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .metric-card-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .info-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .interp-text {
        color: #4a5e6e;
        line-height: 1.65;
        margin-top: 0.6rem;
    }
    .shap-img-wrap {
        display: flex;
        justify-content: center;
        margin: 1.2rem 0;
    }
    .shap-img-wrap img {
        width: 70%;
        height: auto;
    }
    .summary-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-top: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .summary-card-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="shap-hero">
        <div class="shap-title">🔎 Explainable AI (SHAP)</div>
        <p class="shap-subtitle">Understand how the Random Forest model explains fraud predictions using SHAP (SHapley Additive exPlanations).</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Metric Cards ─────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-card-label">Model</div>
            <div class="metric-card-value">Random Forest</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-card-label">Explainability</div>
            <div class="metric-card-value">Tree SHAP</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-card-label">Samples Analysed</div>
            <div class="metric-card-value">500</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-card-label">Output</div>
            <div class="metric-card-value">Global &amp; Local Explanations</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── What is SHAP? ─────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="info-card">
        <strong>What is SHAP?</strong><br><br>
        SHAP (SHapley Additive exPlanations) explains why the model made a prediction by measuring how much
        each feature contributed to the final decision. Positive SHAP values push predictions toward fraud,
        while negative values push predictions toward legitimate transactions. This makes the Random Forest
        model more transparent and easier to interpret.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── SHAP Feature Importance ───────────────────────────────────────────────────
st.markdown('<p class="section-title">Global Feature Importance</p>', unsafe_allow_html=True)
st.markdown('<div class="shap-img-wrap">', unsafe_allow_html=True)
st.image("assets/shap_bar.png", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)
st.markdown(
    """
    <p class="interp-text">
        Features V14, V12, and V4 have the strongest overall influence on the Random Forest model's predictions.
        Their high mean absolute SHAP values indicate that changes in these features consistently shift the
        model's output the most — making them the most critical signals the model relies on to separate
        fraudulent transactions from legitimate ones.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── SHAP Summary Plot ─────────────────────────────────────────────────────────
st.markdown('<p class="section-title">SHAP Summary Plot</p>', unsafe_allow_html=True)
st.markdown('<div class="shap-img-wrap">', unsafe_allow_html=True)
st.image("assets/shap_summary.png", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)
st.markdown(
    """
    <ul class="interp-text">
        <li><strong>Red points</strong> represent higher feature values for that observation.</li>
        <li><strong>Blue points</strong> represent lower feature values for that observation.</li>
        <li>Greater horizontal spread along the x-axis indicates a higher impact on the model's output.</li>
        <li>Features near the top of the plot influence predictions the most across the sampled dataset.</li>
    </ul>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Interpretability Summary Card ─────────────────────────────────────────────
st.markdown(
    """
    <div class="summary-card">
        <div class="summary-card-title">Interpretability Summary</div>
        SHAP improves model transparency by showing how each feature influences individual fraud predictions.
        This makes the Random Forest easier to interpret, helps validate model behaviour, and provides
        confidence that predictions are based on meaningful transaction patterns.
    </div>
    """,
    unsafe_allow_html=True,
)
