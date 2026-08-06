import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .about-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f4faf2 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem;
        margin-bottom: 1rem;
    }
    .about-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .about-subtitle {
        color: #4a6076;
        margin-bottom: 0;
    }
    .about-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .about-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .feature-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.9rem 1rem;
        margin-bottom: 0.6rem;
        min-height: 5.6rem;
    }
    .feature-icon {
        font-size: 1.35rem;
        margin-bottom: 0.35rem;
    }
    .feature-title {
        font-size: 0.92rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.25rem;
    }
    .feature-desc {
        font-size: 0.82rem;
        color: #4a6076;
        line-height: 1.5;
    }
    .tech-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.9rem 1rem;
        margin-bottom: 0.6rem;
    }
    .tech-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.4rem;
    }
    .tech-card-items {
        font-size: 0.88rem;
        color: #14395c;
        font-weight: 600;
        line-height: 1.7;
    }
    .timeline-wrap {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
    }
    .tl-step {
        display: flex;
        align-items: flex-start;
        margin-bottom: 0.2rem;
    }
    .tl-rail {
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-right: 0.9rem;
        min-width: 1.1rem;
    }
    .tl-dot {
        width: 0.65rem;
        height: 0.65rem;
        border-radius: 50%;
        background: #2f6cb6;
        flex-shrink: 0;
        margin-top: 0.32rem;
    }
    .tl-line {
        width: 2px;
        flex-grow: 1;
        background: #d6e3f3;
        min-height: 1.6rem;
    }
    .tl-label {
        font-size: 0.9rem;
        font-weight: 600;
        color: #14395c;
        padding-top: 0.15rem;
        padding-bottom: 0.5rem;
    }
    .stat-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .stat-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .stat-card-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="about-hero">
        <div class="about-title">ℹ️ About the Project</div>
        <p class="about-subtitle">An end-to-end machine learning system for detecting fraudulent credit card transactions using predictive analytics and explainable AI.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Section 1: Project Overview ──────────────────────────────────────────────
st.markdown('<p class="about-section-title">Project Overview</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="about-card">
        This project detects fraudulent credit card transactions using machine learning models trained on
        real-world European transaction data. It combines predictive modelling with explainability tools
        to offer a complete fraud detection workflow. Users can submit individual transactions or upload
        batch files for analysis, compare model performance across multiple algorithms, and explore how
        the model makes decisions through SHAP-based explanations — all within an interactive Streamlit dashboard.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 2: Key Features ──────────────────────────────────────────────────
st.markdown('<p class="about-section-title">Key Features</p>', unsafe_allow_html=True)

f1, f2, f3 = st.columns(3)

with f1:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Single Transaction Prediction</div>
            <div class="feature-desc">Predict individual transactions with fraud probability and confidence.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with f2:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📂</div>
            <div class="feature-title">Batch Prediction</div>
            <div class="feature-desc">Upload CSV files and analyse multiple transactions simultaneously.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with f3:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Model Comparison</div>
            <div class="feature-desc">Compare multiple machine learning models using evaluation metrics.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

f4, f5, f6 = st.columns(3)

with f4:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Feature Importance</div>
            <div class="feature-desc">Visualize the Random Forest feature importance rankings.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with f5:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🔎</div>
            <div class="feature-title">SHAP Explainability</div>
            <div class="feature-desc">Understand global model behaviour using SHAP visualizations.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with f6:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">Dataset Analysis</div>
            <div class="feature-desc">Explore fraud distribution, statistics and transaction characteristics.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Section 3: Technology Stack ──────────────────────────────────────────────
st.markdown('<p class="about-section-title">Technology Stack</p>', unsafe_allow_html=True)

t1, t2, t3, t4 = st.columns(4)

with t1:
    st.markdown(
        """
        <div class="tech-card">
            <div class="tech-card-label">Machine Learning</div>
            <div class="tech-card-items">
                Random Forest<br>
                XGBoost<br>
                ANN<br>
                Decision Tree<br>
                Logistic Regression<br>
                Naive Bayes
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with t2:
    st.markdown(
        """
        <div class="tech-card">
            <div class="tech-card-label">Frontend</div>
            <div class="tech-card-items">Streamlit</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with t3:
    st.markdown(
        """
        <div class="tech-card">
            <div class="tech-card-label">Backend</div>
            <div class="tech-card-items">Python</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with t4:
    st.markdown(
        """
        <div class="tech-card">
            <div class="tech-card-label">Libraries</div>
            <div class="tech-card-items">
                Pandas<br>
                NumPy<br>
                Scikit-learn<br>
                SHAP<br>
                Matplotlib<br>
                Plotly<br>
                Joblib
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Section 4: Machine Learning Workflow ─────────────────────────────────────
st.markdown('<p class="about-section-title">Machine Learning Workflow</p>', unsafe_allow_html=True)

workflow_steps = [
    "Dataset",
    "Data Preprocessing",
    "Feature Scaling",
    "Model Training",
    "Random Forest Prediction",
    "Performance Evaluation",
    "Explainability using SHAP",
    "Deployment with Streamlit",
]

timeline_html = '<div class="timeline-wrap">'
for i, step in enumerate(workflow_steps):
    is_last = i == len(workflow_steps) - 1
    timeline_html += '<div class="tl-step">'
    timeline_html += '<div class="tl-rail">'
    timeline_html += '<div class="tl-dot"></div>'
    if not is_last:
        timeline_html += '<div class="tl-line"></div>'
    timeline_html += '</div>'
    timeline_html += f'<div class="tl-label">{step}</div>'
    timeline_html += '</div>'
timeline_html += '</div>'

st.markdown(timeline_html, unsafe_allow_html=True)

st.markdown("---")

# ── Section 5: Dataset Information ───────────────────────────────────────────
st.markdown('<p class="about-section-title">Dataset Information</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="about-card">
        <ul style="margin: 0; padding-left: 1.2rem; color: #34495e; line-height: 1.85;">
            <li>European credit card transactions dataset</li>
            <li>PCA-transformed features (V1–V28)</li>
            <li>Time and Amount as original features</li>
            <li>Highly imbalanced binary classification problem</li>
            <li>Goal: Detect fraudulent transactions accurately while minimizing false positives</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 6: Project Highlights ────────────────────────────────────────────
st.markdown('<p class="about-section-title">Project Highlights</p>', unsafe_allow_html=True)

h1, h2, h3, h4 = st.columns(4)

with h1:
    st.markdown(
        """
        <div class="stat-card">
            <div class="stat-card-label">Models Compared</div>
            <div class="stat-card-value">6</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with h2:
    st.markdown(
        """
        <div class="stat-card">
            <div class="stat-card-label">Prediction Modes</div>
            <div class="stat-card-value">2</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with h3:
    st.markdown(
        """
        <div class="stat-card">
            <div class="stat-card-label">Explainability</div>
            <div class="stat-card-value">SHAP</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with h4:
    st.markdown(
        """
        <div class="stat-card">
            <div class="stat-card-label">Deployment</div>
            <div class="stat-card-value">Streamlit</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
