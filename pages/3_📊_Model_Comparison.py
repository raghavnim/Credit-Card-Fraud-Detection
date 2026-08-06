import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Model Comparison",
    page_icon="📊",
    layout="wide",
)

METRIC_COLUMNS = ["Accuracy", "Precision", "Recall", "F1 Score", "ROC AUC"]
CHART_COLORS = ["#4a6fa5", "#5a7d6a", "#6b7280", "#7c8db5", "#8b9a7a", "#64748b", "#94a3b8"]


def _style_chart(ax, ylabel: str) -> None:
    fig = ax.get_figure()
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_ylabel(ylabel, fontsize=10, color="#334155")
    ax.grid(axis="y", linestyle="-", linewidth=0.5, alpha=0.35, color="#cbd5e1")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#e2e8f0")
    ax.spines["bottom"].set_color("#e2e8f0")
    ax.tick_params(labelsize=9, colors="#475569")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right")


def _highlight_best_values(column: pd.Series) -> list[str]:
    if column.name not in METRIC_COLUMNS:
        return [""] * len(column)
    max_value = column.max()
    return [
        "background-color: #eef2f6; font-weight: 600; color: #1e293b;"
        if value == max_value
        else ""
        for value in column
    ]


def _render_bar_chart(models: pd.Series, values: pd.Series, ylabel: str, ylim: tuple[float, float] | None = None) -> None:
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.bar(models, values, color=CHART_COLORS[: len(models)], width=0.62, edgecolor="none")
    _style_chart(ax, ylabel)
    if ylim is not None:
        ax.set_ylim(*ylim)
    fig.tight_layout(pad=1.2)
    st.pyplot(fig)
    plt.close(fig)


st.markdown(
    """
    <style>
    .mc-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
    }
    .mc-hero-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .mc-hero-subtitle {
        color: #4a6076;
        line-height: 1.55;
        margin-bottom: 0.4rem;
    }
    .mc-hero-desc {
        font-size: 0.88rem;
        color: #5a7189;
        line-height: 1.55;
        margin-bottom: 0;
    }
    .mc-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .mc-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .mc-metric-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
        margin-bottom: 0.6rem;
    }
    .mc-metric-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .mc-metric-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .mc-best-card {
        background: #f0faf4;
        border: 1px solid #b8e2c8;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #1a5c33;
        line-height: 1.65;
    }
    .mc-best-title {
        font-size: 1.15rem;
        font-weight: 800;
        color: #1a7a42;
        margin-bottom: 0.3rem;
    }
    .mc-best-model {
        font-size: 1.4rem;
        font-weight: 800;
        color: #14532d;
        margin-bottom: 0.5rem;
    }
    .mc-best-checks {
        font-size: 0.88rem;
        color: #166534;
        line-height: 1.8;
    }
    .mc-flow-wrap {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-wrap: wrap;
        gap: 0.3rem;
    }
    .mc-flow-step {
        background: #f4f8fd;
        border: 1px solid #dce9fa;
        border-radius: 10px;
        padding: 0.5rem 0.8rem;
        font-size: 0.82rem;
        font-weight: 600;
        color: #14395c;
        text-align: center;
        white-space: nowrap;
    }
    .mc-flow-arrow {
        color: #2f6cb6;
        font-size: 1rem;
        font-weight: 700;
        padding: 0 0.1rem;
    }
    .mc-insight-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.5rem;
        min-height: 5rem;
    }
    .mc-insight-title {
        font-size: 0.9rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.2rem;
    }
    .mc-insight-desc {
        font-size: 0.82rem;
        color: #4a6076;
        line-height: 1.5;
    }
    .mc-rank-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.45rem;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .mc-rank-medal {
        font-size: 1.2rem;
        flex-shrink: 0;
    }
    .mc-rank-name {
        font-size: 0.92rem;
        font-weight: 700;
        color: #14395c;
    }
    .mc-rank-score {
        font-size: 0.78rem;
        color: #7a93a8;
        margin-left: auto;
        font-weight: 600;
    }
    .mc-highlight {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .mc-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    .mc-footer {
        text-align: center;
        padding: 1rem 0 0.5rem;
        color: #7a93a8;
        font-size: 0.78rem;
        line-height: 1.65;
    }
    .mc-footer-title {
        font-weight: 700;
        color: #14395c;
        font-size: 0.85rem;
        margin-bottom: 0.2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Data (unchanged) ─────────────────────────────────────────────────────────
comparison = pd.read_csv("assets/model_metrics.csv")
best_model = comparison.sort_values(by="F1 Score", ascending=False).iloc[0]
ranked = comparison.sort_values(by="F1 Score", ascending=False).reset_index(drop=True)

# ══════════════════════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="mc-hero">
        <div class="mc-hero-title">📊 Machine Learning Model Comparison</div>
        <p class="mc-hero-subtitle">Compare the performance of multiple supervised machine learning algorithms trained on the European Credit Card Fraud Detection dataset.</p>
        <p class="mc-hero-desc">Evaluate each model using Accuracy, Precision, Recall, F1 Score and ROC-AUC to identify the most effective fraud detection algorithm.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Workflow ─────────────────────────────────────────────────────────────────
pipeline_steps = ["📁 Dataset", "⚙️ Preprocessing", "🏋️ Training", "📊 Evaluation", "⚖️ Comparison", "🏆 Best Model"]
flow_html = '<div class="mc-flow-wrap">'
for i, step in enumerate(pipeline_steps):
    flow_html += f'<div class="mc-flow-step">{step}</div>'
    if i < len(pipeline_steps) - 1:
        flow_html += '<div class="mc-flow-arrow">→</div>'
flow_html += "</div>"
st.markdown(flow_html, unsafe_allow_html=True)

# ── Best Model Card ──────────────────────────────────────────────────────────
st.markdown(
    f"""
    <div class="mc-best-card">
        <div class="mc-best-title">🏆 Best Performing Model</div>
        <div class="mc-best-model">{best_model['ModelName']}</div>
        <div class="mc-best-checks">
            ✓ Highest F1 Score ({best_model['F1 Score']:.4f})<br>
            ✓ Strong Precision ({best_model['Precision']:.4f})<br>
            ✓ High Recall ({best_model['Recall']:.4f})<br>
            ✓ Excellent ROC AUC ({best_model['ROC AUC']:.4f})
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Summary Cards ────────────────────────────────────────────────────────────
s1, s2, s3, s4 = st.columns(4)

with s1:
    st.markdown(
        f'<div class="mc-metric-card"><div class="mc-metric-label">Models Compared</div><div class="mc-metric-value">{len(comparison)}</div></div>',
        unsafe_allow_html=True,
    )
with s2:
    st.markdown(
        f'<div class="mc-metric-card"><div class="mc-metric-label">Best Model</div><div class="mc-metric-value">{best_model["ModelName"]}</div></div>',
        unsafe_allow_html=True,
    )
with s3:
    st.markdown(
        f'<div class="mc-metric-card"><div class="mc-metric-label">Evaluation Metrics</div><div class="mc-metric-value">{len(METRIC_COLUMNS)}</div></div>',
        unsafe_allow_html=True,
    )
with s4:
    st.markdown(
        '<div class="mc-metric-card"><div class="mc-metric-label">Dataset Size</div><div class="mc-metric-value">284,807</div></div>',
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Performance Table ────────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Performance Metrics</p>', unsafe_allow_html=True)

styled_table = comparison.style.apply(_highlight_best_values, axis=0).format(
    {column: "{:.4f}" for column in METRIC_COLUMNS}
)
st.dataframe(styled_table, use_container_width=True, hide_index=True)

# ── Metric Explanations ─────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Understanding the Metrics</p>', unsafe_allow_html=True)

me1, me2, me3, me4, me5 = st.columns(5)

metric_explanations = [
    ("Accuracy", "Percentage of correct predictions across all classes."),
    ("Precision", "How many predicted frauds were actually fraud."),
    ("Recall", "How many real frauds were successfully detected."),
    ("F1 Score", "Harmonic mean balancing Precision and Recall."),
    ("ROC AUC", "Overall model discrimination capability."),
]

for col, (title, desc) in zip([me1, me2, me3, me4, me5], metric_explanations):
    with col:
        st.markdown(
            f"""
            <div class="mc-insight-card">
                <div class="mc-insight-title">{title}</div>
                <div class="mc-insight-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ── Charts ───────────────────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Metric Comparisons</p>', unsafe_allow_html=True)

plot_cols = st.columns(2)
with plot_cols[0]:
    st.caption("Accuracy")
    _render_bar_chart(comparison["ModelName"], comparison["Accuracy"], "Accuracy", ylim=(0.9, 1.0))
with plot_cols[1]:
    st.caption("Precision")
    _render_bar_chart(comparison["ModelName"], comparison["Precision"], "Precision")

plot_cols = st.columns(2)
with plot_cols[0]:
    st.caption("Recall")
    _render_bar_chart(comparison["ModelName"], comparison["Recall"], "Recall")
with plot_cols[1]:
    st.caption("F1 Score")
    _render_bar_chart(comparison["ModelName"], comparison["F1 Score"], "F1 Score")

st.markdown("---")

st.markdown('<p class="mc-section-title">Evaluation Curves</p>', unsafe_allow_html=True)

curve_col1, curve_col2 = st.columns(2)
with curve_col1:
    st.caption("ROC Curve")
    st.image("assets/roc_curve.png", use_container_width=True)
with curve_col2:
    st.caption("Precision-Recall Curve")
    st.image("assets/pr_curve.png", use_container_width=True)

st.markdown("---")

# ── Model Ranking ────────────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Model Ranking (by F1 Score)</p>', unsafe_allow_html=True)

medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣", "6️⃣", "7️⃣"]
for i, row in ranked.iterrows():
    medal = medals[i] if i < len(medals) else f"{i+1}."
    st.markdown(
        f"""
        <div class="mc-rank-card">
            <div class="mc-rank-medal">{medal}</div>
            <div class="mc-rank-name">{row['ModelName']}</div>
            <div class="mc-rank-score">F1: {row['F1 Score']:.4f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Model Insights ───────────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Model Insights</p>', unsafe_allow_html=True)

model_insights = [
    ("🌲 Random Forest", "Excellent balance between Recall and Precision. Robust ensemble method."),
    ("⚡ XGBoost", "Powerful boosting algorithm with competitive performance."),
    ("🧠 ANN", "Captures nonlinear relationships in high-dimensional data."),
    ("🌳 Decision Tree", "Fast and interpretable but prone to overfitting."),
    ("📈 Logistic Regression", "Simple linear baseline for binary classification."),
    ("📊 Naive Bayes", "Fast probabilistic classifier with independence assumption."),
]

mi_row1 = st.columns(3)
for i, (title, desc) in enumerate(model_insights[:3]):
    with mi_row1[i]:
        st.markdown(
            f"""
            <div class="mc-insight-card">
                <div class="mc-insight-title">{title}</div>
                <div class="mc-insight-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

mi_row2 = st.columns(3)
for i, (title, desc) in enumerate(model_insights[3:]):
    with mi_row2[i]:
        st.markdown(
            f"""
            <div class="mc-insight-card">
                <div class="mc-insight-title">{title}</div>
                <div class="mc-insight-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ── Why Random Forest? ───────────────────────────────────────────────────────
st.markdown(
    """
    <div class="mc-highlight">
        <div class="mc-highlight-title">Why Random Forest?</div>
        Random Forest was selected as the deployment model because it achieved the strongest balance
        across all evaluation metrics on this highly imbalanced dataset. As an ensemble learning method,
        it combines hundreds of decision trees to reduce overfitting and improve generalization. It
        handles nonlinear feature relationships effectively and is robust to noise — making it well
        suited for real-world fraud detection where transaction patterns are complex and unpredictable.
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Why Multiple Metrics? ────────────────────────────────────────────────────
st.markdown(
    """
    <div class="mc-card">
        <strong>Why Multiple Metrics?</strong><br><br>
        In fraud detection, <strong>Accuracy alone is misleading</strong> because the dataset is highly
        imbalanced — a model that predicts every transaction as legitimate would still achieve 99.8%
        accuracy. <strong>Precision</strong> measures the quality of fraud alerts, <strong>Recall</strong>
        ensures real fraud cases are caught, <strong>F1 Score</strong> balances both, and <strong>ROC AUC</strong>
        evaluates overall discrimination capability. All five metrics together provide a complete picture of
        model performance.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Key Observations ─────────────────────────────────────────────────────────
st.markdown('<p class="mc-section-title">Key Observations</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="mc-card">
        <ul style="margin: 0; padding-left: 1.2rem; line-height: 1.85;">
            <li>Random Forest achieved the strongest balance across all metrics.</li>
            <li>Accuracy alone is misleading because of severe class imbalance (578:1 ratio).</li>
            <li>F1 Score and Recall are more informative for fraud detection evaluation.</li>
            <li>Ensemble models (Random Forest, XGBoost) outperform linear classifiers.</li>
            <li>ANN provides a strong nonlinear alternative with competitive F1 performance.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Final Recommendation ────────────────────────────────────────────────────
st.markdown(
    f"""
    <div class="mc-best-card" style="margin-top: 1rem;">
        <strong>Final Recommendation</strong><br><br>
        Based on the evaluation metrics, <strong>{best_model['ModelName']}</strong> provides the most
        balanced performance for highly imbalanced fraud detection datasets, making it the preferred
        deployment model for this application.
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    """
    <div class="mc-footer">
        <div class="mc-footer-title">Model Comparison Module</div>
        Powered by Scikit-learn · Evaluation based on five standard classification metrics<br>
        Designed for educational purposes, portfolio presentation and practical fraud detection analysis.
    </div>
    """,
    unsafe_allow_html=True,
)
