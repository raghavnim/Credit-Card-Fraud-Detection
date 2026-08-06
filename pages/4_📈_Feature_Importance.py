import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Feature Importance",
    page_icon="📈",
    layout="wide",
)

st.markdown(
    """
    <style>
    .fi-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem;
        margin-bottom: 1rem;
    }
    .fi-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .fi-subtitle {
        color: #4a6076;
        margin-bottom: 0;
    }
    .fi-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .fi-card-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .fi-card-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .fi-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .fi-info-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .fi-text {
        color: #4a5e6e;
        line-height: 1.65;
        margin-top: 0.6rem;
    }
    .fi-rank-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.6rem;
    }
    .fi-rank-num {
        font-size: 0.72rem;
        font-weight: 700;
        color: #2f6cb6;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.2rem;
    }
    .fi-rank-feature {
        font-size: 1.1rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.15rem;
    }
    .fi-rank-score {
        font-size: 0.85rem;
        font-weight: 600;
        color: #7a93a8;
        margin-bottom: 0.3rem;
    }
    .fi-rank-desc {
        font-size: 0.82rem;
        color: #4a5e6e;
        line-height: 1.5;
    }
    .fi-tier-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
    }
    .fi-tier-label {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .fi-tier-desc {
        font-size: 0.84rem;
        color: #4a5e6e;
        line-height: 1.55;
    }
    .fi-highlight-card {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .fi-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Load data ────────────────────────────────────────────────────────────────
importance = pd.read_csv("assets/feature_importance.csv")
importance = importance.sort_values("Importance", ascending=False).reset_index(drop=True)

top5 = importance.head(5)
most_important = importance.iloc[0]
least_important = importance.iloc[-1]
avg_importance = importance["Importance"].mean()
max_importance = importance["Importance"].max()

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="fi-hero">
        <div class="fi-title">📈 Feature Importance</div>
        <p class="fi-subtitle">Understand which transaction features contribute the most to the Random Forest model's decision making.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Info Cards ───────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        """
        <div class="fi-card">
            <div class="fi-card-label">Model</div>
            <div class="fi-card-value">Random Forest</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
        <div class="fi-card">
            <div class="fi-card-label">Importance Method</div>
            <div class="fi-card-value">Gini Importance</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        f"""
        <div class="fi-card">
            <div class="fi-card-label">Features</div>
            <div class="fi-card-value">{len(importance)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        """
        <div class="fi-card">
            <div class="fi-card-label">Output</div>
            <div class="fi-card-value">Global Ranking</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── What is Feature Importance? ──────────────────────────────────────────────
st.markdown(
    """
    <div class="fi-info-card">
        <strong>What is Feature Importance?</strong><br><br>
        Feature Importance is a global interpretation method that ranks features by their overall
        contribution to the model's predictions across the entire dataset. In Random Forest, this is
        measured by how much each feature reduces impurity (Gini impurity) when used as a split in
        individual decision trees. Features with higher importance scores are used more frequently to
        create accurate decision boundaries. This ranking reveals what the model has learned from the
        training data and which variables it relies on the most.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Feature Importance Chart ─────────────────────────────────────────────────
st.markdown('<p class="fi-section-title">Feature Importance Ranking</p>', unsafe_allow_html=True)

chart_data = importance.sort_values("Importance", ascending=True)

fig = px.bar(
    chart_data,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    color_continuous_scale=["#d6e3f3", "#2f6cb6"],
)
fig.update_layout(
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="sans-serif", size=13, color="#14395c"),
    xaxis_title="Importance Score",
    yaxis_title="",
    coloraxis_showscale=False,
    margin=dict(l=10, r=30, t=20, b=40),
    height=420,
    xaxis=dict(gridcolor="#f0f3f7", zeroline=False),
    yaxis=dict(gridcolor="#f0f3f7"),
    bargap=0.3,
)
fig.update_traces(marker_line_width=0)

st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ── Interpretation ───────────────────────────────────────────────────────────
top5_names = ", ".join(top5["Feature"].tolist()[:-1]) + " and " + top5["Feature"].tolist()[-1]

st.markdown(
    f"""
    <p class="fi-text">
        The Random Forest model relies most heavily on <strong>{top5_names}</strong>.
        These features contribute the largest reduction in decision-tree impurity and therefore play the
        greatest role in distinguishing fraudulent transactions from legitimate ones.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Top 5 Feature Cards ─────────────────────────────────────────────────────
st.markdown('<p class="fi-section-title">Top 5 Features</p>', unsafe_allow_html=True)

rank_descriptions = [
    "Highest overall contribution to fraud classification.",
    "Second strongest signal for separating fraud from legitimate transactions.",
    "Third most influential variable in the model's decision boundaries.",
    "Provides significant impurity reduction across the ensemble.",
    "Rounds out the top five with consistent predictive contribution.",
]

cols = st.columns(5)
for i, col in enumerate(cols):
    row = top5.iloc[i]
    with col:
        st.markdown(
            f"""
            <div class="fi-rank-card">
                <div class="fi-rank-num">#{i + 1}</div>
                <div class="fi-rank-feature">{row['Feature']}</div>
                <div class="fi-rank-score">{row['Importance']:.4f}</div>
                <div class="fi-rank-desc">{rank_descriptions[i]}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# ── Importance Distribution ──────────────────────────────────────────────────
st.markdown('<p class="fi-section-title">Importance Distribution</p>', unsafe_allow_html=True)

d1, d2, d3 = st.columns(3)

with d1:
    st.markdown(
        """
        <div class="fi-tier-card">
            <div class="fi-tier-label" style="color: #2f6cb6;">High Importance</div>
            <div class="fi-tier-desc">
                These features strongly influence predictions. The model splits on them frequently and
                they produce the largest reductions in impurity.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with d2:
    st.markdown(
        """
        <div class="fi-tier-card">
            <div class="fi-tier-label" style="color: #3a9067;">Medium Importance</div>
            <div class="fi-tier-desc">
                These features support decision making. They are used in a meaningful number of splits
                and contribute to the model's overall accuracy.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with d3:
    st.markdown(
        """
        <div class="fi-tier-card">
            <div class="fi-tier-label" style="color: #7a93a8;">Low Importance</div>
            <div class="fi-tier-desc">
                These features still contribute to the model but have smaller overall impact. They
                refine predictions in specific subtrees of the ensemble.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Feature Importance vs SHAP ───────────────────────────────────────────────
st.markdown(
    """
    <div class="fi-highlight-card">
        <div class="fi-highlight-title">Feature Importance vs SHAP</div>
        <strong>Feature Importance</strong> answers: <em>"Which features matter most overall?"</em><br>
        It provides a global ranking based on how frequently and effectively each feature is used
        across all decision trees in the ensemble.<br><br>
        <strong>SHAP</strong> answers: <em>"Why was THIS transaction predicted this way?"</em><br>
        It explains individual predictions by measuring each feature's contribution to a specific output.<br><br>
        Both methods complement each other — Feature Importance identifies the most influential variables globally,
        while SHAP provides local, per-prediction transparency.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── Model Insights ───────────────────────────────────────────────────────────
st.markdown('<p class="fi-section-title">Model Insights</p>', unsafe_allow_html=True)

i1, i2, i3, i4 = st.columns(4)

with i1:
    st.markdown(
        f"""
        <div class="fi-card">
            <div class="fi-card-label">Most Important Feature</div>
            <div class="fi-card-value">{most_important['Feature']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with i2:
    st.markdown(
        f"""
        <div class="fi-card">
            <div class="fi-card-label">Highest Importance</div>
            <div class="fi-card-value">{max_importance:.4f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with i3:
    st.markdown(
        f"""
        <div class="fi-card">
            <div class="fi-card-label">Least Important Feature</div>
            <div class="fi-card-value">{least_important['Feature']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with i4:
    st.markdown(
        f"""
        <div class="fi-card">
            <div class="fi-card-label">Average Importance</div>
            <div class="fi-card-value">{avg_importance:.4f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# ── Key Takeaways ────────────────────────────────────────────────────────────
st.markdown('<p class="fi-section-title">Key Takeaways</p>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="fi-info-card">
        <ul style="margin: 0; padding-left: 1.2rem; line-height: 1.85;">
            <li>Random Forest concentrates on a small number of highly informative variables to drive its predictions.</li>
            <li>Feature importance measures overall contribution across the entire dataset, not individual transactions.</li>
            <li>Lower-ranked features are not useless — they simply have less average influence on impurity reduction.</li>
            <li>Local prediction explanations are available on the <strong>SHAP Explainability</strong> page.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Full Table ───────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown('<p class="fi-section-title">Complete Feature Importance Scores</p>', unsafe_allow_html=True)
st.dataframe(importance, use_container_width=True, hide_index=True)
