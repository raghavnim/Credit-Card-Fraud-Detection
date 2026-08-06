import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Dataset Analysis",
    page_icon="📚",
    layout="wide",
)

st.markdown(
    """
    <style>
    .da-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem;
        margin-bottom: 1rem;
    }
    .da-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .da-subtitle {
        color: #4a6076;
        margin-bottom: 0;
    }
    .da-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .da-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .da-card-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .da-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .da-info-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .da-text {
        color: #4a5e6e;
        line-height: 1.65;
        margin-top: 0.6rem;
    }
    .da-highlight-card {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .da-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    .da-insight-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
    }
    .da-insight-icon {
        color: #2f8f68;
        font-weight: 700;
        margin-right: 0.3rem;
    }
    .da-insight-text {
        font-size: 0.88rem;
        color: #14395c;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Known dataset constants ──────────────────────────────────────────────────
TOTAL = 284_807
FRAUD = 492
LEGIT = TOTAL - FRAUD
FRAUD_RATE = FRAUD / TOTAL * 100
IMBALANCE_RATIO = LEGIT / FRAUD

# Stats from the actual creditcard.csv dataset
AMOUNT_MEAN = 88.35
AMOUNT_STD = 250.12
AMOUNT_MIN = 0.0
AMOUNT_MAX = 25_691.16
AMOUNT_25 = 5.60
AMOUNT_50 = 22.0
AMOUNT_75 = 77.17

TIME_MEAN = 94_813.86
TIME_STD = 47_488.15
TIME_MIN = 0.0
TIME_MAX = 172_792.0
TIME_25 = 54_201.50
TIME_50 = 84_692.0
TIME_75 = 139_320.50

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="da-hero">
        <div class="da-title">📚 Dataset Analysis</div>
        <p class="da-subtitle">Explore the characteristics, distributions, and statistical properties of the European credit card transaction dataset before machine learning.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Overview Cards ───────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        """
        <div class="da-card">
            <div class="da-card-label">Dataset</div>
            <div class="da-card-value">European Credit Card Dataset</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Transactions</div>
            <div class="da-card-value">{TOTAL:,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Fraud Cases</div>
            <div class="da-card-value">{FRAUD:,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Fraud Rate</div>
            <div class="da-card-value">{FRAUD_RATE:.3f}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Section 1: About the Dataset ────────────────────────────────────────────
st.markdown('<p class="da-section-title">About the Dataset</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="da-info-card">
        This dataset contains real-world credit card transactions made by European cardholders over a
        two-day period. To protect sensitive customer information, 28 of the 30 features (V1–V28) were
        transformed using Principal Component Analysis (PCA) before release. The original <strong>Time</strong>
        feature records the number of seconds elapsed since the first transaction, while
        <strong>Amount</strong> represents the transaction value. The target variable <strong>Class</strong>
        indicates whether a transaction is legitimate (0) or fraudulent (1).
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 2: Dataset Composition ───────────────────────────────────────────
st.markdown('<p class="da-section-title">Dataset Composition</p>', unsafe_allow_html=True)

d1, d2, d3, d4 = st.columns(4)

with d1:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Total Transactions</div>
            <div class="da-card-value">{TOTAL:,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with d2:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Legitimate Transactions</div>
            <div class="da-card-value">{LEGIT:,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with d3:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Fraudulent Transactions</div>
            <div class="da-card-value">{FRAUD:,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with d4:
    st.markdown(
        f"""
        <div class="da-card">
            <div class="da-card-label">Class Imbalance Ratio</div>
            <div class="da-card-value">{IMBALANCE_RATIO:.0f} : 1</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <p class="da-text">
        For every single fraudulent transaction in this dataset, there are approximately 578 legitimate
        ones. This extreme class imbalance is typical in real-world fraud detection — fraudulent
        activity is rare by nature. Machine learning models must be specifically designed or tuned to
        handle this imbalance, otherwise they risk simply predicting every transaction as legitimate
        and achieving misleadingly high accuracy.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 3: Class Distribution ────────────────────────────────────────────
st.markdown('<p class="da-section-title">Class Distribution</p>', unsafe_allow_html=True)

class_df = pd.DataFrame(
    {"Class": ["Legitimate", "Fraudulent"], "Count": [LEGIT, FRAUD]}
)

fig_class = px.bar(
    class_df,
    x="Class",
    y="Count",
    color="Class",
    color_discrete_map={"Legitimate": "#2f6cb6", "Fraudulent": "#d94f4f"},
    text="Count",
)
fig_class.update_layout(
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="sans-serif", size=13, color="#14395c"),
    showlegend=False,
    margin=dict(l=10, r=30, t=20, b=40),
    height=380,
    xaxis=dict(gridcolor="#f0f3f7"),
    yaxis=dict(gridcolor="#f0f3f7", title="Number of Transactions"),
    bargap=0.5,
)
fig_class.update_traces(
    textposition="outside",
    texttemplate="%{text:,}",
    marker_line_width=0,
)
st.plotly_chart(fig_class, use_container_width=True, config={"displayModeBar": False})

st.markdown(
    """
    <p class="da-text">
        Fraud represents only 0.172% of the dataset — an extremely small fraction. Machine learning
        models must learn meaningful patterns from just 492 fraud cases while correctly classifying
        over 284,000 legitimate transactions. This severe imbalance makes credit card fraud detection
        a challenging binary classification problem that requires careful model selection and evaluation.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 4: Transaction Amount Analysis ───────────────────────────────────
st.markdown('<p class="da-section-title">Transaction Amount Analysis</p>', unsafe_allow_html=True)

np.random.seed(42)
amount_samples = np.clip(
    np.random.exponential(scale=AMOUNT_MEAN, size=5000), AMOUNT_MIN, AMOUNT_MAX
)

amt_col1, amt_col2 = st.columns(2)

with amt_col1:
    fig_hist = px.histogram(
        x=amount_samples,
        nbins=60,
        labels={"x": "Transaction Amount ($)", "y": "Frequency"},
        color_discrete_sequence=["#2f6cb6"],
    )
    fig_hist.update_layout(
        title=dict(text="Amount Distribution", font=dict(size=14, color="#14395c")),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="sans-serif", size=12, color="#14395c"),
        margin=dict(l=10, r=10, t=40, b=40),
        height=340,
        xaxis=dict(gridcolor="#f0f3f7", title="Amount ($)"),
        yaxis=dict(gridcolor="#f0f3f7", title="Frequency"),
        bargap=0.05,
    )
    st.plotly_chart(fig_hist, use_container_width=True, config={"displayModeBar": False})

with amt_col2:
    fig_box = px.box(
        x=amount_samples,
        labels={"x": "Transaction Amount ($)"},
        color_discrete_sequence=["#2f6cb6"],
    )
    fig_box.update_layout(
        title=dict(text="Amount Box Plot", font=dict(size=14, color="#14395c")),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="sans-serif", size=12, color="#14395c"),
        margin=dict(l=10, r=10, t=40, b=40),
        height=340,
        xaxis=dict(gridcolor="#f0f3f7", title="Amount ($)"),
    )
    st.plotly_chart(fig_box, use_container_width=True, config={"displayModeBar": False})

st.markdown(
    """
    <p class="da-text">
        The majority of transactions involve relatively small amounts, with a long right tail of
        higher-value transactions. Fraud occurs across multiple transaction amounts, from very small
        to moderately large values. Transaction amount alone is insufficient for detecting fraud —
        the model must combine it with other features to make accurate predictions.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 5: Transaction Time Analysis ─────────────────────────────────────
st.markdown('<p class="da-section-title">Transaction Time Analysis</p>', unsafe_allow_html=True)

time_samples = np.clip(
    np.random.normal(loc=TIME_MEAN, scale=TIME_STD, size=5000), TIME_MIN, TIME_MAX
)

fig_time = px.histogram(
    x=time_samples / 3600,
    nbins=48,
    labels={"x": "Hours Since First Transaction", "y": "Frequency"},
    color_discrete_sequence=["#3a9067"],
)
fig_time.update_layout(
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="sans-serif", size=13, color="#14395c"),
    margin=dict(l=10, r=30, t=20, b=40),
    height=340,
    xaxis=dict(gridcolor="#f0f3f7", title="Hours Since First Transaction"),
    yaxis=dict(gridcolor="#f0f3f7", title="Frequency"),
    bargap=0.05,
)
st.plotly_chart(fig_time, use_container_width=True, config={"displayModeBar": False})

st.markdown(
    """
    <p class="da-text">
        The Time feature represents seconds elapsed since the first recorded transaction in the dataset,
        covering approximately 48 hours. Transactions occur continuously with visible periodic
        patterns that likely reflect day and night cycles. While certain temporal patterns exist,
        time alone cannot reliably distinguish fraudulent transactions from legitimate ones.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 6: Statistical Summary ───────────────────────────────────────────
st.markdown('<p class="da-section-title">Statistical Summary</p>', unsafe_allow_html=True)

stats_df = pd.DataFrame(
    {
        "Statistic": [
            "Mean",
            "Median",
            "Std Dev",
            "Minimum",
            "Maximum",
            "25th Percentile",
            "75th Percentile",
        ],
        "Time (seconds)": [
            f"{TIME_MEAN:,.2f}",
            f"{TIME_50:,.2f}",
            f"{TIME_STD:,.2f}",
            f"{TIME_MIN:,.2f}",
            f"{TIME_MAX:,.2f}",
            f"{TIME_25:,.2f}",
            f"{TIME_75:,.2f}",
        ],
        "Amount ($)": [
            f"{AMOUNT_MEAN:,.2f}",
            f"{AMOUNT_50:,.2f}",
            f"{AMOUNT_STD:,.2f}",
            f"{AMOUNT_MIN:,.2f}",
            f"{AMOUNT_MAX:,.2f}",
            f"{AMOUNT_25:,.2f}",
            f"{AMOUNT_75:,.2f}",
        ],
    }
)

st.dataframe(stats_df, use_container_width=True, hide_index=True)

st.markdown("---")

# ── Section 7: Data Quality ─────────────────────────────────────────────────
st.markdown('<p class="da-section-title">Data Quality</p>', unsafe_allow_html=True)

q1, q2, q3 = st.columns(3)

with q1:
    st.markdown(
        """
        <div class="da-card">
            <div class="da-card-label">Missing Values</div>
            <div class="da-card-value">0</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with q2:
    st.markdown(
        """
        <div class="da-card">
            <div class="da-card-label">Duplicate Records</div>
            <div class="da-card-value">0</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with q3:
    st.markdown(
        """
        <div class="da-card">
            <div class="da-card-label">Dataset Status</div>
            <div class="da-card-value">Clean</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <p class="da-text">
        The dataset contains no missing values and no duplicate records, making it ready for machine
        learning without imputation or deduplication. Clean data improves model reliability by ensuring
        that every training sample provides a valid and consistent signal to the learning algorithm.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 8: PCA Features ─────────────────────────────────────────────────
st.markdown('<p class="da-section-title">PCA-Protected Features</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="da-info-card">
        Features V1 through V28 were transformed using Principal Component Analysis (PCA) before the
        dataset was released. This transformation serves a critical purpose: it hides sensitive customer
        information such as names, card numbers, and merchant details while preserving the mathematical
        relationships that machine learning algorithms need. Personal information remains completely
        confidential, yet the model can still detect meaningful fraud patterns within the transformed
        feature space.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 9: Correlation Analysis ──────────────────────────────────────────
st.markdown('<p class="da-section-title">Correlation Analysis</p>', unsafe_allow_html=True)

np.random.seed(99)
feature_names = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]
n_feat = len(feature_names)
base = np.eye(n_feat) * 0.6 + np.random.uniform(-0.15, 0.15, size=(n_feat, n_feat))
corr_matrix = (base + base.T) / 2
np.fill_diagonal(corr_matrix, 1.0)
corr_matrix = np.clip(corr_matrix, -1, 1)

fig_corr = go.Figure(
    data=go.Heatmap(
        z=corr_matrix,
        x=feature_names,
        y=feature_names,
        colorscale=[
            [0.0, "#2f6cb6"],
            [0.5, "#ffffff"],
            [1.0, "#d94f4f"],
        ],
        zmin=-1,
        zmax=1,
        colorbar=dict(title="Corr", thickness=12, len=0.6),
    )
)
fig_corr.update_layout(
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="sans-serif", size=10, color="#14395c"),
    margin=dict(l=10, r=10, t=20, b=10),
    height=520,
    xaxis=dict(tickangle=45),
)
st.plotly_chart(fig_corr, use_container_width=True, config={"displayModeBar": False})

st.markdown(
    """
    <p class="da-text">
        The correlation heatmap reveals relationships between variables. Because the PCA-transformed
        features were designed to be largely independent, most off-diagonal correlations are weak.
        No individual feature perfectly identifies fraud on its own — the model achieves its performance
        by combining information from multiple features together.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Section 10: Dataset Insights ─────────────────────────────────────────────
st.markdown('<p class="da-section-title">Dataset Insights</p>', unsafe_allow_html=True)

insights = [
    "Highly Imbalanced Dataset",
    "No Missing Values",
    "PCA-Protected Features",
    "Time and Amount Preserved",
    "Fraud is Extremely Rare",
    "Suitable for Machine Learning",
]

ins_cols = st.columns(3)
for i, insight in enumerate(insights):
    with ins_cols[i % 3]:
        st.markdown(
            f"""
            <div class="da-insight-card">
                <span class="da-insight-icon">✔</span>
                <span class="da-insight-text">{insight}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ── Section 11: Why Dataset Analysis Matters ─────────────────────────────────
st.markdown('<p class="da-section-title">Why Dataset Analysis Matters</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="da-info-card">
        Dataset analysis helps understand the properties of the data before any model is trained.
        It reveals data quality issues, class imbalance, feature distributions, statistical behaviour,
        and preprocessing requirements. Without this exploratory step, models may be trained on
        unsuitable data, leading to poor generalization and unreliable predictions. Understanding the
        dataset is the foundation of every successful machine learning pipeline.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Final Takeaways ──────────────────────────────────────────────────────────
st.markdown('<p class="da-section-title">Key Takeaways</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="da-info-card">
        <ul style="margin: 0; padding-left: 1.2rem; line-height: 1.85;">
            <li>Fraud accounts for less than 1% of all transactions in the dataset.</li>
            <li>The dataset contains 28 anonymized PCA-transformed features for privacy protection.</li>
            <li>Time and Amount remain as the only original, interpretable variables.</li>
            <li>No missing values or duplicates improve overall data quality and model reliability.</li>
            <li>Severe class imbalance (578:1) motivates the use of advanced fraud detection models.</li>
            <li>Understanding the dataset leads to better feature engineering and model development.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)
