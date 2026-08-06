import streamlit as st

st.set_page_config(
    page_title="Credit Card Fraud Detection Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .db-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f2faf5 50%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.4rem 1.5rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
        gap: 1.3rem;
    }
    .db-hero-icon {
        font-size: 3rem;
        line-height: 1;
        flex-shrink: 0;
        margin-top: 0.15rem;
    }
    .db-hero-content { flex-grow: 1; }
    .db-hero-title {
        font-size: 2rem;
        font-weight: 800;
        color: #0f2f4f;
        margin-bottom: 0.3rem;
    }
    .db-hero-subtitle {
        font-size: 1rem;
        color: #38516b;
        margin-bottom: 0.5rem;
        line-height: 1.55;
    }
    .db-hero-desc {
        font-size: 0.88rem;
        color: #4a6076;
        line-height: 1.6;
        margin-bottom: 0;
    }
    .db-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .db-card-icon { font-size: 1.4rem; margin-bottom: 0.25rem; }
    .db-card-label {
        font-size: 0.75rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.15rem;
    }
    .db-card-value {
        font-size: 1.3rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.1rem;
    }
    .db-card-sub {
        font-size: 0.78rem;
        color: #7a93a8;
    }
    .db-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .db-info-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .db-feature-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.6rem;
        min-height: 5.4rem;
    }
    .db-feature-icon { font-size: 1.3rem; margin-bottom: 0.3rem; }
    .db-feature-title {
        font-size: 0.92rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.2rem;
    }
    .db-feature-desc {
        font-size: 0.82rem;
        color: #4a6076;
        line-height: 1.5;
    }
    .db-flow-wrap {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1.1rem 1.2rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-wrap: wrap;
        gap: 0.3rem;
    }
    .db-flow-step {
        background: #f4f8fd;
        border: 1px solid #dce9fa;
        border-radius: 10px;
        padding: 0.55rem 0.85rem;
        font-size: 0.82rem;
        font-weight: 600;
        color: #14395c;
        text-align: center;
        white-space: nowrap;
    }
    .db-flow-arrow {
        color: #2f6cb6;
        font-size: 1rem;
        font-weight: 700;
        padding: 0 0.15rem;
    }
    .db-badge-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 0.4rem;
    }
    .db-badge {
        font-size: 0.82rem;
        font-weight: 600;
        color: #14395c;
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 8px;
        padding: 0.4rem 0.75rem;
    }
    .db-nav-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.5rem;
    }
    .db-nav-title {
        font-size: 0.9rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.15rem;
    }
    .db-nav-desc {
        font-size: 0.8rem;
        color: #4a6076;
        line-height: 1.45;
    }
    .db-cta-card {
        background: linear-gradient(130deg, #eef6ff 0%, #f2faf5 100%);
        border: 1px solid #dce9fa;
        border-radius: 14px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
        text-align: center;
    }
    .db-cta-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.4rem;
    }
    .db-cta-text {
        font-size: 0.88rem;
        color: #4a6076;
        line-height: 1.6;
    }
    .db-cta-arrow {
        font-size: 1.3rem;
        color: #2f6cb6;
        margin-top: 0.4rem;
    }
    .db-footer {
        text-align: center;
        padding: 1rem 0 0.5rem;
        color: #7a93a8;
        font-size: 0.78rem;
        line-height: 1.65;
    }
    .db-footer-title {
        font-weight: 700;
        color: #14395c;
        font-size: 0.85rem;
        margin-bottom: 0.2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="db-hero">
        <div class="db-hero-icon">🛡️</div>
        <div class="db-hero-content">
            <div class="db-hero-title">Credit Card Fraud Detection Dashboard</div>
            <div class="db-hero-subtitle">An end-to-end machine learning system for detecting fraudulent credit card transactions using Random Forest and Explainable AI.</div>
            <div class="db-hero-desc">This dashboard combines predictive analytics, model evaluation, dataset exploration and SHAP-based explainability into a single interactive application for financial fraud detection.</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# PROJECT SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
s1, s2, s3, s4 = st.columns(4)

with s1:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-icon">🗄️</div>
            <div class="db-card-label">Dataset</div>
            <div class="db-card-value">284,807</div>
            <div class="db-card-sub">Transactions</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s2:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-icon">🚨</div>
            <div class="db-card-label">Fraud Cases</div>
            <div class="db-card-value">492</div>
            <div class="db-card-sub">Detected Samples</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s3:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-icon">🤖</div>
            <div class="db-card-label">Models</div>
            <div class="db-card-value">6</div>
            <div class="db-card-sub">Algorithms Compared</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s4:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-icon">🔎</div>
            <div class="db-card-label">Explainability</div>
            <div class="db-card-value">SHAP</div>
            <div class="db-card-sub">Transparent AI</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PLATFORM FEATURES
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">Platform Features</p>', unsafe_allow_html=True)

features = [
    ("🔍", "Single Prediction", "Predict whether an individual transaction is fraudulent."),
    ("📂", "Batch Prediction", "Analyze thousands of transactions from a CSV file."),
    ("📊", "Model Comparison", "Compare six machine learning models using multiple evaluation metrics."),
    ("📈", "Feature Importance", "Visualize which variables contribute the most to the Random Forest model."),
    ("🔎", "SHAP Explainability", "Explain why an individual prediction was made using SHAP values."),
    ("📚", "Dataset Analysis", "Explore dataset distributions, statistics, correlations and class imbalance."),
]

f_cols_a = st.columns(3)
for i, (icon, title, desc) in enumerate(features[:3]):
    with f_cols_a[i]:
        st.markdown(
            f"""
            <div class="db-feature-card">
                <div class="db-feature-icon">{icon}</div>
                <div class="db-feature-title">{title}</div>
                <div class="db-feature-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

f_cols_b = st.columns(3)
for i, (icon, title, desc) in enumerate(features[3:]):
    with f_cols_b[i]:
        st.markdown(
            f"""
            <div class="db-feature-card">
                <div class="db-feature-icon">{icon}</div>
                <div class="db-feature-title">{title}</div>
                <div class="db-feature-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SYSTEM WORKFLOW
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">System Workflow</p>', unsafe_allow_html=True)

workflow_steps = [
    "📁 Dataset",
    "⚙️ Preprocessing",
    "📐 Feature Scaling",
    "🌲 Random Forest",
    "📊 Evaluation",
    "🔎 SHAP",
    "✅ Decision",
]

flow_html = '<div class="db-flow-wrap">'
for i, step in enumerate(workflow_steps):
    flow_html += f'<div class="db-flow-step">{step}</div>'
    if i < len(workflow_steps) - 1:
        flow_html += '<div class="db-flow-arrow">→</div>'
flow_html += "</div>"

st.markdown(flow_html, unsafe_allow_html=True)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# WHY THIS DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">Why This Dashboard?</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="db-info-card">
        Fraud detection systems require both high predictive performance and interpretability.
        A model that achieves strong accuracy but operates as a black box is difficult to trust
        in financial decision making. This application integrates <strong>Fraud Prediction</strong>,
        <strong>Model Evaluation</strong>, <strong>Explainable AI</strong>, and
        <strong>Dataset Exploration</strong> into one unified dashboard — providing a complete
        view of the machine learning pipeline from raw data to transparent, explainable predictions.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# TECHNOLOGY STACK
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">Technology Stack</p>', unsafe_allow_html=True)

techs = [
    "Python", "Streamlit", "Scikit-learn", "Random Forest", "Pandas",
    "NumPy", "Matplotlib", "Plotly", "SHAP", "Joblib",
]

badges_html = '<div class="db-info-card"><div class="db-badge-grid">'
for tech in techs:
    badges_html += f'<span class="db-badge">{tech}</span>'
badges_html += "</div></div>"

st.markdown(badges_html, unsafe_allow_html=True)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# KEY CAPABILITIES
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">Key Capabilities</p>', unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-label">Prediction Modes</div>
            <div class="db-card-value">2</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-label">Models Compared</div>
            <div class="db-card-value">6</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-label">Dataset Size</div>
            <div class="db-card-value">284,807</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k4:
    st.markdown(
        """
        <div class="db-card">
            <div class="db-card-label">Explainability</div>
            <div class="db-card-value">SHAP</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# APPLICATION NAVIGATION
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="db-section-title">Explore the Dashboard</p>', unsafe_allow_html=True)

nav_items = [
    ("🛡️", "Dashboard", "Overview of the complete project."),
    ("🔍", "Single Prediction", "Predict one transaction."),
    ("📂", "Batch Prediction", "Upload CSV files for bulk fraud detection."),
    ("📊", "Model Comparison", "Compare machine learning models."),
    ("📈", "Feature Importance", "Understand the model globally."),
    ("🔎", "SHAP Explainability", "Explain individual predictions."),
    ("📚", "Dataset Analysis", "Explore the dataset before model training."),
]

# Row 1: 4 cards
nav_row1 = st.columns(4)
for i, (icon, title, desc) in enumerate(nav_items[:4]):
    with nav_row1[i]:
        st.markdown(
            f"""
            <div class="db-nav-card">
                <div class="db-nav-title">{icon} {title}</div>
                <div class="db-nav-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Row 2: 3 cards
nav_row2 = st.columns(4)
for i, (icon, title, desc) in enumerate(nav_items[4:7]):
    with nav_row2[i]:
        st.markdown(
            f"""
            <div class="db-nav-card">
                <div class="db-nav-title">{icon} {title}</div>
                <div class="db-nav-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# GET STARTED
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="db-cta-card">
        <div class="db-cta-title">Start Exploring</div>
        <div class="db-cta-text">Use the navigation menu on the left to explore prediction tools, model evaluation, explainability techniques and dataset insights.</div>
        <div class="db-cta-arrow">← Sidebar</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="db-footer">
        <div class="db-footer-title">Credit Card Fraud Detection Dashboard</div>
        Developed using Machine Learning, Random Forest and Explainable AI (SHAP)<br>
        Designed for educational purposes, portfolio presentation and practical fraud detection analysis.
    </div>
    """,
    unsafe_allow_html=True,
)
