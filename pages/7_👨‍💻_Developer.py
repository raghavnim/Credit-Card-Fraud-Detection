import base64
import streamlit as st

st.set_page_config(
    page_title="Developer",
    page_icon="👨‍💻",
    layout="wide",
)


@st.cache_data
def _load_avatar_b64() -> str:
    with open("assets/raghav.png", "rb") as f:
        return base64.b64encode(f.read()).decode()


avatar_b64 = _load_avatar_b64()

st.markdown(
    """
    <style>
    .dev-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f5fbf2 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
    }
    .dev-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .dev-subtitle {
        color: #4a6076;
        line-height: 1.55;
        margin-bottom: 0;
    }
    .dev-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .dev-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    /* ── Profile ────────────────────────────────────────── */
    .profile-wrap {
        display: flex;
        gap: 1.5rem;
        align-items: flex-start;
    }
    .profile-avatar {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #d6e3f3;
        box-shadow: 0 2px 8px rgba(18,59,94,0.10);
        flex-shrink: 0;
    }
    .profile-info { flex-grow: 1; }
    .profile-name {
        font-size: 1.25rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.15rem;
    }
    .profile-role {
        font-size: 0.9rem;
        font-weight: 600;
        color: #2f6cb6;
        margin-bottom: 0.1rem;
    }
    .profile-institute {
        font-size: 0.85rem;
        color: #4a6076;
        margin-bottom: 0.15rem;
    }
    .profile-project {
        font-size: 0.82rem;
        color: #5a7189;
        margin-bottom: 0.6rem;
    }
    .profile-interests {
        display: flex;
        flex-wrap: wrap;
        gap: 0.35rem;
    }
    .profile-interest-tag {
        font-size: 0.75rem;
        font-weight: 600;
        color: #2f6cb6;
        background: #edf4fc;
        border: 1px solid #d6e3f3;
        border-radius: 6px;
        padding: 0.2rem 0.55rem;
    }
    /* ── Contact cards ──────────────────────────────────── */
    .contact-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
        text-decoration: none;
        display: block;
        transition: border-color 0.2s, box-shadow 0.2s;
    }
    .contact-card:hover {
        border-color: #2f6cb6;
        box-shadow: 0 2px 10px rgba(47,108,182,0.12);
    }
    .contact-icon { font-size: 1.3rem; margin-bottom: 0.2rem; }
    .contact-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.2rem;
    }
    .contact-value {
        font-size: 0.85rem;
        font-weight: 600;
        color: #2f6cb6;
    }
    /* ── Generic cards ──────────────────────────────────── */
    .info-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .info-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .info-card-value {
        font-size: 1.05rem;
        font-weight: 800;
        color: #123b5e;
    }
    .skill-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 0.45rem;
    }
    .skill-badge {
        font-size: 0.82rem;
        font-weight: 600;
        color: #14395c;
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 8px;
        padding: 0.4rem 0.75rem;
    }
    .highlight-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.45rem;
    }
    .highlight-icon {
        color: #2f8f68;
        font-weight: 700;
        margin-right: 0.3rem;
    }
    .highlight-text {
        font-size: 0.88rem;
        color: #14395c;
        font-weight: 600;
    }
    .dev-highlight {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .dev-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    .dev-footer {
        text-align: center;
        padding: 1rem 0 0.5rem;
        color: #7a93a8;
        font-size: 0.78rem;
        line-height: 1.65;
    }
    .dev-footer-name {
        font-weight: 800;
        color: #14395c;
        font-size: 0.92rem;
        margin-bottom: 0.1rem;
    }
    .dev-footer-links a {
        color: #2f6cb6;
        text-decoration: none;
        font-weight: 600;
        margin: 0 0.3rem;
    }
    .dev-footer-links a:hover { text-decoration: underline; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="dev-hero">
        <div class="dev-title">👨‍💻 Developer</div>
        <p class="dev-subtitle">Meet the developer behind this machine learning fraud detection system.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# DEVELOPER PROFILE
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Developer Profile</p>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="dev-card">
        <div class="profile-wrap">
            <img class="profile-avatar" src="data:image/png;base64,{avatar_b64}" alt="Raghav Nimgaonkar" />
            <div class="profile-info">
                <div class="profile-name">Raghav Nimgaonkar</div>
                <div class="profile-role">Computer Science Engineering Student</div>
                <div class="profile-institute">Visvesvaraya National Institute of Technology (VNIT), Nagpur</div>
                <div class="profile-project">Credit Card Fraud Detection using Machine Learning, Deep Learning and Explainable AI</div>
                <div class="profile-interests">
                    <span class="profile-interest-tag">Machine Learning</span>
                    <span class="profile-interest-tag">Artificial Intelligence</span>
                    <span class="profile-interest-tag">Data Science</span>
                    <span class="profile-interest-tag">Full Stack Development</span>
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# CONTACT INFORMATION
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Contact Information</p>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(
        """
        <a class="contact-card" href="mailto:raghavnimgaonkar2010@gmail.com" target="_blank">
            <div class="contact-icon">📧</div>
            <div class="contact-label">Email</div>
            <div class="contact-value">raghavnimgaonkar2010@gmail.com</div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
        <a class="contact-card" href="https://github.com/raghavnim" target="_blank">
            <div class="contact-icon">🐙</div>
            <div class="contact-label">GitHub</div>
            <div class="contact-value">github.com/raghavnim</div>
        </a>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        """
        <a class="contact-card" href="https://www.linkedin.com/in/raghavnim/" target="_blank">
            <div class="contact-icon">💼</div>
            <div class="contact-label">LinkedIn</div>
            <div class="contact-value">linkedin.com/in/raghavnim</div>
        </a>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PROJECT INFORMATION
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Project Information</p>', unsafe_allow_html=True)

p1, p2, p3, p4 = st.columns(4)

with p1:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Project</div>
            <div class="info-card-value">Credit Card Fraud Detection System</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with p2:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Language</div>
            <div class="info-card-value">Python</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with p3:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Framework</div>
            <div class="info-card-value">Streamlit</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with p4:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Machine Learning</div>
            <div class="info-card-value">Random Forest</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# TECHNOLOGIES USED
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Technologies Used</p>', unsafe_allow_html=True)

skills = [
    "Python",
    "Machine Learning",
    "Random Forest",
    "Data Analysis",
    "Feature Engineering",
    "SHAP Explainability",
    "Model Evaluation",
    "Streamlit",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Plotly",
]

badges_html = '<div class="dev-card"><div class="skill-grid">'
for skill in skills:
    badges_html += f'<span class="skill-badge">{skill}</span>'
badges_html += "</div></div>"

st.markdown(badges_html, unsafe_allow_html=True)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PROJECT HIGHLIGHTS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Project Highlights</p>', unsafe_allow_html=True)

highlights = [
    "End-to-End ML Pipeline",
    "Multiple ML Models",
    "Deep Learning Models",
    "Explainable AI (SHAP)",
    "Dataset Analysis",
    "Batch Prediction",
    "Feature Importance",
    "Streamlit Deployment",
    "Professional Dashboard UI",
    "Random Forest Final Model",
]

h_cols_a = st.columns(5)
for i, highlight in enumerate(highlights[:5]):
    with h_cols_a[i]:
        st.markdown(
            f"""
            <div class="highlight-card">
                <span class="highlight-icon">✓</span>
                <span class="highlight-text">{highlight}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

h_cols_b = st.columns(5)
for i, highlight in enumerate(highlights[5:]):
    with h_cols_b[i]:
        st.markdown(
            f"""
            <div class="highlight-card">
                <span class="highlight-icon">✓</span>
                <span class="highlight-text">{highlight}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PROJECT STATISTICS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">Project Statistics</p>', unsafe_allow_html=True)

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Models Implemented</div>
            <div class="info-card-value">6</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s2:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Prediction Modes</div>
            <div class="info-card-value">2</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s3:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Explainability</div>
            <div class="info-card-value">SHAP</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s4:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-label">Deployment</div>
            <div class="info-card-value">Streamlit</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# ABOUT THE DEVELOPER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="dev-section-title">About the Developer</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="dev-highlight">
        <div class="dev-highlight-title">About This Project</div>
        This project was built as a practical implementation of machine learning and explainable AI
        concepts. It demonstrates the complete workflow from data preprocessing and exploratory analysis
        to model comparison, deployment and prediction explainability through an interactive Streamlit
        dashboard.
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown(
    """
    <div class="dev-footer">
        <div>Built by</div>
        <div class="dev-footer-name">Raghav Nimgaonkar</div>
        <div>Computer Science Engineering · VNIT Nagpur</div>
        <div style="margin-top: 0.3rem;">Machine Learning · Deep Learning · Explainable AI</div>
        <div class="dev-footer-links" style="margin-top: 0.4rem;">
            <a href="https://github.com/raghavnim" target="_blank">GitHub</a> |
            <a href="https://www.linkedin.com/in/raghavnim/" target="_blank">LinkedIn</a> |
            <a href="mailto:raghavnimgaonkar2010@gmail.com">Email</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
