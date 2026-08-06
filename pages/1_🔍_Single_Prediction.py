from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
from predict import predict_transaction

# ── Sample transactions (unchanged) ──────────────────────────────────────────

SAMPLE_LEGITIMATE_TRANSACTION = {
    "Time": 82450.0,
    "Amount": 0.76,
    "V1": 1.31453919005614,
    "V2": 0.590642763250075,
    "V3": -0.66659342070355,
    "V4": 0.716564340123453,
    "V5": 0.301977869959298,
    "V6": -1.12546746514505,
    "V7": 0.388880528388934,
    "V8": -0.288389638013591,
    "V9": -0.132137450666675,
    "V10": -0.597738927671465,
    "V11": -0.325346640449052,
    "V12": -0.21643537583917,
    "V13": 0.0842040799280351,
    "V14": -1.0546305617385,
    "V15": 0.967932032509217,
    "V16": 0.601226266062646,
    "V17": 0.631116638308353,
    "V18": 0.29507796789341,
    "V19": -0.136150702482415,
    "V20": -0.0580404050390117,
    "V21": -0.170307279387637,
    "V22": -0.429655035253663,
    "V23": -0.141340683112249,
    "V24": -0.200194626075649,
    "V25": 0.639491494374774,
    "V26": 0.399475692421549,
    "V27": -0.0343210089575542,
    "V28": 0.0316924132520412,
}

SAMPLE_FRAUD_TRANSACTION = {
    "Time": 406.0,
    "Amount": 0.0,
    "V1": -2.3122265423263,
    "V2": 1.95199201064158,
    "V3": -1.60985073229769,
    "V4": 3.9979055875468,
    "V5": -0.522187864667764,
    "V6": -1.42654531920595,
    "V7": -2.53738730624579,
    "V8": 1.39165724829804,
    "V9": -2.77008927719433,
    "V10": -2.77227214465915,
    "V11": 3.20203320709635,
    "V12": -2.89990738849473,
    "V13": -0.595221881324605,
    "V14": -4.28925378244217,
    "V15": 0.389724120274487,
    "V16": -1.14074717980657,
    "V17": -2.83005567450437,
    "V18": -0.0168224681808257,
    "V19": 0.416955705037907,
    "V20": 0.126910559061474,
    "V21": 0.517232370861764,
    "V22": -0.0350493686052974,
    "V23": -0.465211076182388,
    "V24": 0.320198198514526,
    "V25": 0.0445191674731724,
    "V26": 0.177839798284401,
    "V27": 0.261145002567677,
    "V28": -0.143275874698919,
}


# ── Session helpers (unchanged) ──────────────────────────────────────────────

def _clear_prediction_result() -> None:
    st.session_state.pop("sp_prediction_result", None)
    st.session_state.pop("sp_predicted_features", None)


def _apply_sample_transaction(sample: dict) -> None:
    _clear_prediction_result()
    st.session_state["sp_time"] = sample["Time"]
    st.session_state["sp_amount"] = sample["Amount"]
    for i in range(1, 29):
        st.session_state[f"v{i}"] = sample[f"V{i}"]


def _clear_form() -> None:
    st.session_state["sp_time"] = 0.0
    st.session_state["sp_amount"] = 0.0
    for i in range(1, 29):
        st.session_state[f"v{i}"] = 0.0
    _clear_prediction_result()


# ── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Single Prediction",
    page_icon="🔍",
    layout="wide",
)

st.markdown(
    """
    <style>
    .sp-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
    }
    .sp-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .sp-subtitle {
        color: #4a6076;
        margin-bottom: 0.4rem;
        line-height: 1.55;
    }
    .sp-desc {
        font-size: 0.88rem;
        color: #5a7189;
        line-height: 1.55;
        margin-bottom: 0;
    }
    .sp-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .sp-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .sp-metric-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
    }
    .sp-metric-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .sp-metric-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .sp-flow-wrap {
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
    .sp-flow-step {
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
    .sp-flow-step-active {
        background: #2f6cb6;
        border: 1px solid #2f6cb6;
        color: #ffffff;
    }
    .sp-flow-arrow {
        color: #2f6cb6;
        font-size: 1rem;
        font-weight: 700;
        padding: 0 0.1rem;
    }
    .sp-status-legit {
        background: #f0faf4;
        border: 1px solid #b8e2c8;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sp-status-legit-title {
        font-size: 1.3rem;
        font-weight: 800;
        color: #1a7a42;
    }
    .sp-status-fraud {
        background: #fdf2f2;
        border: 1px solid #e8b4b4;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sp-status-fraud-title {
        font-size: 1.3rem;
        font-weight: 800;
        color: #c0392b;
    }
    .sp-prob-bar-bg {
        height: 1rem;
        border-radius: 8px;
        background: linear-gradient(90deg, #27ae60 0%, #f1c40f 40%, #e67e22 65%, #c0392b 100%);
        position: relative;
        margin: 0.6rem 0 0.4rem;
    }
    .sp-prob-marker {
        position: absolute;
        top: -4px;
        width: 4px;
        height: calc(100% + 8px);
        background: #123b5e;
        border-radius: 2px;
    }
    .sp-prob-labels {
        display: flex;
        justify-content: space-between;
        font-size: 0.72rem;
        color: #7a93a8;
        font-weight: 600;
    }
    .sp-highlight {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .sp-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    .sp-footer {
        text-align: center;
        padding: 1rem 0 0.5rem;
        color: #7a93a8;
        font-size: 0.78rem;
        line-height: 1.65;
    }
    .sp-footer-title {
        font-weight: 700;
        color: #14395c;
        font-size: 0.85rem;
        margin-bottom: 0.2rem;
    }
    .stButton button {
        border-radius: 12px;
        border: 1px solid #2f6cb6;
        background: linear-gradient(135deg, #2f6cb6 0%, #2f8f68 100%);
        color: #ffffff;
        font-weight: 700;
        min-height: 2.8rem;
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
    <div class="sp-hero">
        <div class="sp-title">🔍 Single Transaction Prediction</div>
        <p class="sp-subtitle">Analyze an individual credit card transaction and estimate its probability of being fraudulent using the trained Random Forest model.</p>
        <p class="sp-desc">Enter transaction details, run prediction, and understand the model's confidence and decision using explainable AI.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# STEP INDICATOR
# ══════════════════════════════════════════════════════════════════════════════
has_result = "sp_prediction_result" in st.session_state
active_step = 3 if has_result else -1

steps = ["① Enter Features", "② Predict", "③ Review Results", "④ Explain Decision"]
flow_html = '<div class="sp-flow-wrap">'
for i, step in enumerate(steps):
    cls = "sp-flow-step sp-flow-step-active" if i <= active_step else "sp-flow-step"
    flow_html += f'<div class="{cls}">{step}</div>'
    if i < len(steps) - 1:
        flow_html += '<div class="sp-flow-arrow">→</div>'
flow_html += "</div>"
st.markdown(flow_html, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# INPUT FORM + INFO SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
form_col, info_col = st.columns([3, 1])

with info_col:
    st.markdown('<p class="sp-section-title">About These Features</p>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="sp-card" style="font-size: 0.85rem;">
            <strong>Time</strong> — Seconds elapsed since the first transaction in the dataset.<br><br>
            <strong>Amount</strong> — Monetary value of the transaction.<br><br>
            <strong>V1–V28</strong> — PCA-protected numerical features used by the model. Original customer
            information is intentionally hidden for privacy.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="sp-highlight" style="font-size: 0.85rem;">
            <div class="sp-highlight-title">Why aren't V1–V28 understandable?</div>
            The original variables were transformed using Principal Component Analysis (PCA) before
            publication to protect sensitive customer information while preserving patterns useful
            for fraud detection.
        </div>
        """,
        unsafe_allow_html=True,
    )

with form_col:
    st.markdown('<p class="sp-section-title">Transaction Details</p>', unsafe_allow_html=True)

    sample_col1, sample_col2, sample_col3 = st.columns(3)
    with sample_col1:
        st.button(
            "Load Sample Legitimate Transaction",
            on_click=_apply_sample_transaction,
            args=(SAMPLE_LEGITIMATE_TRANSACTION,),
        )
    with sample_col2:
        st.button(
            "Load Sample Fraud Transaction",
            on_click=_apply_sample_transaction,
            args=(SAMPLE_FRAUD_TRANSACTION,),
        )
    with sample_col3:
        st.button("Clear Form", on_click=_clear_form)

    # ── Feature input fields ─────────────────────────────────────────────────
    features = []

    col1, col2 = st.columns(2)

    with col1:
        time = st.number_input("Time", value=0.0, key="sp_time")
        amount = st.number_input("Amount", value=0.0, key="sp_amount")

    features.append(time)

    for i in range(1, 15):
        with col1:
            value = st.number_input(f"V{i}", value=0.0, key=f"v{i}")
        features.append(value)

    for i in range(15, 29):
        with col2:
            value = st.number_input(f"V{i}", value=0.0, key=f"v{i}")
        features.append(value)

    # Match model training order: Time, V1, V2, ..., V28, Amount
    features.append(amount)

current_features = tuple(features)

if "sp_prediction_result" in st.session_state:
    predicted_features = st.session_state.get("sp_predicted_features")
    if predicted_features != current_features:
        _clear_prediction_result()

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PREDICT BUTTON
# ══════════════════════════════════════════════════════════════════════════════
if st.button("🔍 Predict Transaction", use_container_width=True):
    prediction, confidence, fraud_probability = predict_transaction(features)

    st.session_state["sp_prediction_result"] = {
        "prediction": prediction,
        "confidence": confidence,
        "fraud_probability": fraud_probability,
        "timestamp": datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %b %Y, %I:%M:%S %p IST"),
    }
    st.session_state["sp_predicted_features"] = current_features

# ══════════════════════════════════════════════════════════════════════════════
# RESULTS
# ══════════════════════════════════════════════════════════════════════════════
if "sp_prediction_result" in st.session_state:
    result = st.session_state["sp_prediction_result"]
    prediction = result["prediction"]
    confidence = result["confidence"]
    fraud_probability = result["fraud_probability"]
    timestamp = result.get("timestamp", "—")

    st.markdown("---")

    # ── Status banner ────────────────────────────────────────────────────────
    if prediction == 1:
        st.markdown(
            """
            <div class="sp-status-fraud">
                <div class="sp-status-fraud-title">🚨 Fraudulent Transaction Detected</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="sp-status-legit">
                <div class="sp-status-legit-title">✅ Legitimate Transaction</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Metric cards ─────────────────────────────────────────────────────────
    r1, r2, r3, r4 = st.columns(4)

    with r1:
        pred_label = "Fraud" if prediction == 1 else "Legitimate"
        st.markdown(
            f"""
            <div class="sp-metric-card">
                <div class="sp-metric-label">Prediction</div>
                <div class="sp-metric-value">{pred_label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r2:
        st.markdown(
            f"""
            <div class="sp-metric-card">
                <div class="sp-metric-label">Fraud Probability</div>
                <div class="sp-metric-value">{fraud_probability:.2f}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r3:
        st.markdown(
            f"""
            <div class="sp-metric-card">
                <div class="sp-metric-label">Confidence</div>
                <div class="sp-metric-value">{confidence:.2f}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r4:
        st.markdown(
            """
            <div class="sp-metric-card">
                <div class="sp-metric-label">Model</div>
                <div class="sp-metric-value">Random Forest</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Probability gauge ────────────────────────────────────────────────────
    st.markdown('<p class="sp-section-title">Fraud Probability</p>', unsafe_allow_html=True)
    marker_pos = min(max(fraud_probability, 0), 100)
    st.markdown(
        f"""
        <div class="sp-card" style="padding: 0.9rem 1.2rem;">
            <div class="sp-prob-bar-bg">
                <div class="sp-prob-marker" style="left: {marker_pos}%;"></div>
            </div>
            <div class="sp-prob-labels">
                <span>0% — Safe</span>
                <span>50% — Uncertain</span>
                <span>100% — Fraud</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Model interpretation ─────────────────────────────────────────────────
    st.markdown('<p class="sp-section-title">Model Interpretation</p>', unsafe_allow_html=True)
    if prediction == 1:
        interp_text = (
            "This transaction contains feature patterns commonly associated with fraudulent "
            "activity. The Random Forest model detected a combination of values across the "
            "PCA-transformed features that are statistically more frequent in historical fraud "
            "cases than in legitimate transactions."
        )
    else:
        interp_text = (
            "The transaction characteristics closely resemble historical legitimate behaviour. "
            "The Random Forest model found that the combination of feature values falls within "
            "ranges typically observed in normal, non-fraudulent transactions."
        )
    st.markdown(
        f'<div class="sp-card">{interp_text}</div>',
        unsafe_allow_html=True,
    )

    # ── Prediction summary ───────────────────────────────────────────────────
    st.markdown('<p class="sp-section-title">Prediction Summary</p>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="sp-card" style="font-size: 0.88rem;">
            <strong>Prediction:</strong> {"Fraud" if prediction == 1 else "Legitimate"}<br>
            <strong>Fraud Probability:</strong> {fraud_probability:.2f}%<br>
            <strong>Confidence:</strong> {confidence:.2f}%<br>
            <strong>Timestamp:</strong> {timestamp}<br>
            <strong>Model Used:</strong> Random Forest
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # ── What happens next ────────────────────────────────────────────────────
    st.markdown(
        """
        <div class="sp-card">
            <strong>What Happens After Prediction?</strong><br><br>
            <strong>1.</strong> Random Forest predicts fraud probability based on all 30 input features.<br>
            <strong>2.</strong> A confidence score is calculated from the model's class probabilities.<br>
            <strong>3.</strong> The SHAP Explainability page provides feature-level explanations.<br>
            <strong>4.</strong> Users can understand <em>why</em> the model made this specific prediction.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Next step CTA ────────────────────────────────────────────────────────
    st.markdown(
        """
        <div class="sp-highlight">
            <div class="sp-highlight-title">Need More Explanation?</div>
            Open the <strong>SHAP Explainability</strong> page to understand which features
            contributed the most to this prediction.
        </div>
        """,
        unsafe_allow_html=True,
    )

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="sp-footer">
        <div class="sp-footer-title">Single Transaction Prediction</div>
        Powered by Random Forest and Explainable AI (SHAP)
    </div>
    """,
    unsafe_allow_html=True,
)
