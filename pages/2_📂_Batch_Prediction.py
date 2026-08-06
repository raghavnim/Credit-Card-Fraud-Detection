import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Batch Prediction",
    page_icon="📂",
    layout="wide",
)

st.markdown(
    """
    <style>
    .bp-hero {
        background: linear-gradient(130deg, #eef6ff 0%, #f7fcf6 100%);
        border: 1px solid #dce9fa;
        border-radius: 16px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
    }
    .bp-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #123b5e;
        margin-bottom: 0.3rem;
    }
    .bp-subtitle {
        color: #4a6076;
        line-height: 1.55;
        margin-bottom: 0;
    }
    .bp-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.6rem;
    }
    .bp-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .bp-metric-card {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        text-align: center;
        margin-bottom: 0.6rem;
    }
    .bp-metric-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #7a93a8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.3rem;
    }
    .bp-metric-value {
        font-size: 1.15rem;
        font-weight: 800;
        color: #123b5e;
    }
    .bp-flow-wrap {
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
    .bp-flow-step {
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
    .bp-flow-arrow {
        color: #2f6cb6;
        font-size: 1rem;
        font-weight: 700;
        padding: 0 0.1rem;
    }
    .bp-status-success {
        background: #f0faf4;
        border: 1px solid #b8e2c8;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    .bp-status-success-title {
        font-size: 1.2rem;
        font-weight: 800;
        color: #1a7a42;
    }
    .bp-highlight {
        background: #f8fbff;
        border: 1px solid #d6e3f3;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        color: #34495e;
        line-height: 1.65;
    }
    .bp-highlight-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2f6cb6;
        margin-bottom: 0.5rem;
    }
    .bp-panel {
        background: #ffffff;
        border: 1px solid #e2ebf6;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
    }
    .bp-panel-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #14395c;
        margin-bottom: 0.4rem;
    }
    .bp-panel-row {
        font-size: 0.88rem;
        color: #34495e;
        margin-bottom: 0.3rem;
    }
    .bp-footer {
        text-align: center;
        padding: 1rem 0 0.5rem;
        color: #7a93a8;
        font-size: 0.78rem;
        line-height: 1.65;
    }
    .bp-footer-title {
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

# ── Session state (unchanged) ────────────────────────────────────────────────

batch_state_keys = [
    "batch_prediction_uploaded_dataframe",
    "batch_prediction_validation_status",
    "batch_prediction_dataset_summary",
    "batch_prediction_completed",
    "batch_prediction_results_dataframe",
    "batch_prediction_summary_metrics",
    "batch_prediction_downloadable_results",
    "batch_prediction_file_signature",
    "batch_prediction_validation_messages",
    "batch_prediction_file_name",
    "batch_prediction_file_size",
    "prediction_state",
]

for state_key in batch_state_keys:
    if state_key not in st.session_state:
        st.session_state[state_key] = None


def clear_batch_session() -> None:
    for state_key in batch_state_keys:
        st.session_state[state_key] = None


def replace_batch_dataset() -> None:
    dataset_state_keys = [
        "batch_prediction_uploaded_dataframe",
        "batch_prediction_validation_status",
        "batch_prediction_dataset_summary",
        "batch_prediction_completed",
        "batch_prediction_results_dataframe",
        "batch_prediction_summary_metrics",
        "batch_prediction_downloadable_results",
        "batch_prediction_file_signature",
        "batch_prediction_validation_messages",
        "batch_prediction_file_name",
        "batch_prediction_file_size",
        "prediction_state",
    ]
    for state_key in dataset_state_keys:
        st.session_state[state_key] = None
    st.session_state.batch_prediction_uploaded_dataframe = None
    st.rerun()


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="bp-hero">
        <div class="bp-title">📂 Batch Transaction Prediction</div>
        <p class="bp-subtitle">Upload a CSV containing multiple credit card transactions and classify every transaction using the trained Random Forest model. Analyze fraud probability at scale with downloadable prediction results.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Workflow indicator ───────────────────────────────────────────────────────
workflow_steps = ["① Upload CSV", "② Validate Dataset", "③ Predict Fraud", "④ Review Results", "⑤ Download Report"]
flow_html = '<div class="bp-flow-wrap">'
for i, step in enumerate(workflow_steps):
    flow_html += f'<div class="bp-flow-step">{step}</div>'
    if i < len(workflow_steps) - 1:
        flow_html += '<div class="bp-flow-arrow">→</div>'
flow_html += "</div>"
st.markdown(flow_html, unsafe_allow_html=True)

# ── Constants & logic (unchanged) ────────────────────────────────────────────

expected_base_columns = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]
expected_columns_with_class = expected_base_columns + ["Class"]


def is_supported_transaction_dataset(columns: list[str]) -> bool:
    recognized_columns = [column for column in columns if column in expected_columns_with_class]
    return len(recognized_columns) > 0


@st.cache_resource
def load_batch_assets():
    model = joblib.load("models/random_forest_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    return model, scaler


def build_prediction_explanations(predictions: np.ndarray) -> list[str]:
    explanations = []
    for prediction in predictions:
        if int(prediction) == 1:
            explanations.append(
                "High fraud probability. This transaction exhibits patterns similar to previously observed fraudulent transactions."
            )
        else:
            explanations.append(
                "Low fraud probability. This transaction follows patterns commonly observed in legitimate transactions."
            )
    return explanations


def run_batch_prediction(dataframe: pd.DataFrame) -> pd.DataFrame:
    model, scaler = load_batch_assets()

    prediction_input = dataframe.drop(columns=["Class"], errors="ignore")
    model_features = prediction_input[expected_base_columns]

    scaled_features = scaler.transform(model_features)
    predictions = model.predict(scaled_features)
    probabilities = model.predict_proba(scaled_features)

    fraud_class_index = np.where(model.classes_ == 1)[0]
    fraud_index = int(fraud_class_index[0]) if len(fraud_class_index) > 0 else probabilities.shape[1] - 1
    fraud_probabilities = probabilities[:, fraud_index]

    result_dataframe = dataframe.copy()
    result_dataframe["Prediction"] = ["Fraud" if int(prediction) == 1 else "Legitimate" for prediction in predictions]
    result_dataframe["Fraud_Probability"] = np.round(fraud_probabilities, 4)
    result_dataframe["Explanation"] = build_prediction_explanations(predictions)

    return result_dataframe


def format_file_size(size_bytes: int | None) -> str:
    if size_bytes is None:
        return "Unknown"

    size_kb = size_bytes / 1024
    if size_kb >= 1024:
        return f"{size_kb / 1024:.2f} MB"
    return f"{size_kb:.2f} KB"


def get_risk_level(probability: float) -> str:
    if probability >= 0.90:
        return "🔴 Critical"
    if probability >= 0.70:
        return "🟠 High"
    if probability >= 0.40:
        return "🟡 Medium"
    return "🟢 Low"


def style_display_table(display_df: pd.DataFrame):
    def style_prediction(value: str) -> str:
        if "Fraud" in value:
            return "background-color: #fde8e8; color: #b42318; font-weight: 700; border-radius: 999px;"
        return "background-color: #e8f5ee; color: #067647; font-weight: 700; border-radius: 999px;"

    def style_probability(value: str) -> str:
        try:
            numeric_value = float(str(value).replace("%", ""))
        except ValueError:
            return ""

        if numeric_value >= 90:
            return "background-color: #fde8e8; color: #b42318; font-weight: 700;"
        if numeric_value >= 70:
            return "background-color: #fff4e5; color: #b54708; font-weight: 700;"
        if numeric_value >= 40:
            return "background-color: #fef0c7; color: #7a5c00; font-weight: 700;"
        return "background-color: #ecfdf3; color: #067647; font-weight: 700;"

    def style_risk(value: str) -> str:
        if "Critical" in value:
            return "background-color: #fde8e8; color: #b42318; font-weight: 700;"
        if "High" in value:
            return "background-color: #fff4e5; color: #b54708; font-weight: 700;"
        if "Medium" in value:
            return "background-color: #fef0c7; color: #7a5c00; font-weight: 700;"
        return "background-color: #ecfdf3; color: #067647; font-weight: 700;"

    return (
        display_df.style
        .map(style_prediction, subset=["Prediction"])
        .map(style_probability, subset=["Fraud Probability"])
        .map(style_risk, subset=["Risk Level"])
    )


# ── Validation renderer (unchanged logic, styled) ───────────────────────────

def render_validation_results(validation_messages: dict | None) -> None:
    if not validation_messages:
        return

    st.markdown('<p class="bp-section-title">Validation Results</p>', unsafe_allow_html=True)

    missing_required_columns = validation_messages.get("missing_required_columns", [])
    class_exists = bool(validation_messages.get("class_exists", False))
    order_is_correct = bool(validation_messages.get("order_is_correct", False))
    is_not_empty = bool(validation_messages.get("is_not_empty", False))
    no_missing_values = bool(validation_messages.get("no_missing_values", False))
    missing_values_by_column = validation_messages.get("missing_values_by_column", {})

    if len(missing_required_columns) == 0:
        st.success("✅ Required Columns Present")
    else:
        st.error("❌ Missing Columns")
        st.error(f"Missing required columns: {', '.join(missing_required_columns)}")

    if class_exists:
        st.info("Class column detected. It will be ignored during prediction and retained only for reference.")

    if order_is_correct:
        st.success("✅ Column Order Correct")
    else:
        st.error("❌ Invalid Column Order")
        st.warning(
            "Expected column order: Time, V1, V2, ..., V28, Amount or "
            "Time, V1, V2, ..., V28, Amount, Class. "
            "Please reorder columns to match exactly."
        )

    if is_not_empty:
        st.success("✅ Dataset Not Empty")
    else:
        st.error("❌ Dataset is Empty")

    if no_missing_values:
        st.success("✅ No Missing Values")
    else:
        st.error("❌ Missing Values Found")
        if missing_values_by_column:
            missing_df = pd.DataFrame(
                [(column, count) for column, count in missing_values_by_column.items() if count > 0],
                columns=["Column", "MissingCount"],
            )
            st.warning("Missing value counts by column:")
            st.dataframe(missing_df, use_container_width=True)


# ── Current dataset panel (styled) ──────────────────────────────────────────

def render_current_dataset_panel(
    container: st.delta_generator.DeltaGenerator,
    file_name: str,
    file_size_display: str,
    prediction_state_text: str,
) -> None:
    with container.container():
        st.markdown(
            f"""
            <div class="bp-panel">
                <div class="bp-panel-title">📄 Current Dataset</div>
                <div class="bp-panel-row"><strong>Filename:</strong> {file_name}</div>
                <div class="bp-panel-row"><strong>File Size:</strong> {file_size_display}</div>
                <div class="bp-panel-row"><strong>Status:</strong> Loaded ✅</div>
                <div class="bp-panel-row"><strong>Prediction State:</strong> {prediction_state_text}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ── Main dashboard renderer (unchanged logic, styled) ───────────────────────

def render_dashboard(
    current_dataset_panel: st.delta_generator.DeltaGenerator,
    dataframe: pd.DataFrame,
    validation_messages: dict | None,
    dataset_summary: dict,
    validation_passed: bool,
    prediction_results: pd.DataFrame | None,
    prediction_metrics: dict | None,
    prediction_completed: bool,
    class_exists: bool,
    file_name: str,
    file_size_display: str,
) -> None:
    render_validation_results(validation_messages)

    st.markdown("---")
    st.markdown('<p class="bp-section-title">Summary Dashboard</p>', unsafe_allow_html=True)

    s1, s2, s3, s4, s5 = st.columns(5)

    with s1:
        st.markdown(
            f'<div class="bp-metric-card"><div class="bp-metric-label">Rows</div><div class="bp-metric-value">{dataset_summary.get("rows", "--")}</div></div>',
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            f'<div class="bp-metric-card"><div class="bp-metric-label">Columns</div><div class="bp-metric-value">{dataset_summary.get("columns", "--")}</div></div>',
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            f'<div class="bp-metric-card"><div class="bp-metric-label">Memory Usage</div><div class="bp-metric-value">{dataset_summary.get("memory_usage", "--")}</div></div>',
            unsafe_allow_html=True,
        )
    with s4:
        st.markdown(
            f'<div class="bp-metric-card"><div class="bp-metric-label">Missing Values</div><div class="bp-metric-value">{dataset_summary.get("missing_values", "--")}</div></div>',
            unsafe_allow_html=True,
        )
    with s5:
        target_text = "Present" if class_exists else "Not Present"
        st.markdown(
            f'<div class="bp-metric-card"><div class="bp-metric-label">Target Column</div><div class="bp-metric-value">{target_text}</div></div>',
            unsafe_allow_html=True,
        )

    if validation_passed:
        st.success("Dataset validated successfully. Ready for prediction.")
        if not prediction_completed:
            st.info("Ready to run batch prediction.")

        if st.button("🚀 Run Batch Prediction", use_container_width=True, key="run_batch_prediction"):
            try:
                with st.spinner("Analyzing transactions... Running Random Forest model..."):
                    prediction_results = run_batch_prediction(dataframe)

                fraud_predictions = int((prediction_results["Prediction"] == "Fraud").sum())
                legitimate_predictions = int((prediction_results["Prediction"] == "Legitimate").sum())
                average_fraud_probability = float(prediction_results["Fraud_Probability"].mean())
                highest_fraud_probability = float(prediction_results["Fraud_Probability"].max())

                prediction_metrics = {
                    "rows_uploaded": int(len(prediction_results)),
                    "fraud_predictions": fraud_predictions,
                    "legitimate_predictions": legitimate_predictions,
                    "average_fraud_probability": average_fraud_probability,
                    "highest_fraud_probability": highest_fraud_probability,
                }

                st.session_state.batch_prediction_results_dataframe = prediction_results
                st.session_state.batch_prediction_summary_metrics = prediction_metrics
                st.session_state.batch_prediction_downloadable_results = prediction_results.to_csv(index=False).encode("utf-8")
                st.session_state.batch_prediction_completed = True
                st.session_state["prediction_state"] = "Prediction Complete"

                prediction_completed = True
                render_current_dataset_panel(current_dataset_panel, file_name, file_size_display, "Prediction Complete")
                st.success("Batch prediction completed successfully.")
            except FileNotFoundError:
                st.error("Model or scaler file not found. Please ensure models/random_forest_model.pkl and models/scaler.pkl are available.")
            except ValueError as exc:
                st.error(f"Prediction failed due to invalid data or scaling issue: {exc}")
            except Exception as exc:
                st.error(f"Unexpected error during batch prediction: {exc}")

    if prediction_results is not None and prediction_metrics:
        st.markdown("---")

        # ── Prediction completed banner ──────────────────────────────────────
        st.markdown(
            """
            <div class="bp-status-success">
                <div class="bp-status-success-title">✅ Prediction Completed</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<p class="bp-section-title">Prediction Summary</p>', unsafe_allow_html=True)

        fraud_rate = (
            prediction_metrics["fraud_predictions"]
            / prediction_metrics["rows_uploaded"]
        ) * 100

        legitimate_rate = (
            prediction_metrics["legitimate_predictions"]
            / prediction_metrics["rows_uploaded"]
        ) * 100

        summary_values = [
            ("Rows Uploaded", f"{prediction_metrics['rows_uploaded']:,}"),
            ("Fraud Predictions", f"{prediction_metrics['fraud_predictions']:,}"),
            ("Legitimate Predictions", f"{prediction_metrics['legitimate_predictions']:,}"),
            ("Fraud Rate", f"{fraud_rate:.2f}%"),
            ("Avg Fraud Probability", f"{prediction_metrics['average_fraud_probability']*100:.2f}%"),
            ("Max Fraud Probability", f"{prediction_metrics['highest_fraud_probability']*100:.2f}%"),
        ]

        summary_rows = [st.columns(3), st.columns(3)]
        for row_index, row in enumerate(summary_rows):
            for col_index, column in enumerate(row):
                metric_label, metric_value = summary_values[row_index * 3 + col_index]
                with column:
                    st.markdown(
                        f'<div class="bp-metric-card"><div class="bp-metric-label">{metric_label}</div><div class="bp-metric-value">{metric_value}</div></div>',
                        unsafe_allow_html=True,
                    )

        prediction_results_original = prediction_results.copy()

        sorted_results = prediction_results.sort_values(
            by="Fraud_Probability",
            ascending=False
        ).reset_index(drop=True)

        st.markdown("---")
        st.markdown('<p class="bp-section-title">Prediction Distribution</p>', unsafe_allow_html=True)

        prediction_counts = (
            sorted_results["Prediction"]
            .value_counts()
            .reset_index()
        )

        prediction_counts.columns = ["Prediction", "Count"]

        fig = px.pie(
            prediction_counts,
            names="Prediction",
            values="Count",
            hole=0.45,
            color="Prediction",
            color_discrete_map={"Legitimate": "#2f6cb6", "Fraud": "#d94f4f"},
        )
        fig.update_layout(
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            font=dict(family="sans-serif", size=13, color="#14395c"),
            margin=dict(l=10, r=10, t=30, b=10),
            height=380,
        )

        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        st.markdown(
            '<p class="bp-card" style="font-size: 0.85rem;">The donut chart shows the split between fraud and legitimate predictions across all uploaded transactions.</p>',
            unsafe_allow_html=True,
        )

        st.markdown("---")
        st.markdown('<p class="bp-section-title">Fraud Probability Distribution</p>', unsafe_allow_html=True)

        hist_fig = px.histogram(
            sorted_results,
            x="Fraud_Probability",
            nbins=20,
            color="Prediction",
            barmode="overlay",
            color_discrete_map={"Legitimate": "#2f6cb6", "Fraud": "#d94f4f"},
        )

        hist_fig.update_layout(
            xaxis_title="Fraud Probability",
            yaxis_title="Number of Transactions",
            bargap=0.05,
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            font=dict(family="sans-serif", size=13, color="#14395c"),
            margin=dict(l=10, r=10, t=20, b=40),
            height=360,
            xaxis=dict(gridcolor="#f0f3f7"),
            yaxis=dict(gridcolor="#f0f3f7"),
        )

        st.plotly_chart(hist_fig, use_container_width=True, config={"displayModeBar": False})

        st.markdown(
            '<p class="bp-card" style="font-size: 0.85rem;">This histogram shows how fraud probabilities are distributed across the dataset. Peaks near 0 indicate mostly legitimate traffic.</p>',
            unsafe_allow_html=True,
        )

        top_fraud = sorted_results.head(10).copy()
        top_fraud_display = pd.DataFrame(
            {
                "Rank": range(1, len(top_fraud) + 1),
                "Amount": top_fraud["Amount"],
                "Fraud Probability": (top_fraud["Fraud_Probability"] * 100).round(2).astype(str) + "%",
                "Prediction": top_fraud["Prediction"].map(lambda value: "🔴 Fraud" if value == "Fraud" else "🟢 Legitimate"),
                "Risk Level": top_fraud["Fraud_Probability"].map(get_risk_level),
                "Explanation": top_fraud["Explanation"],
            }
        )

        st.markdown("---")
        st.markdown('<p class="bp-section-title">🚨 Top Suspicious Transactions</p>', unsafe_allow_html=True)

        styled_top_fraud = style_display_table(top_fraud_display)
        st.dataframe(
            styled_top_fraud,
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("---")

        # ── Download section ─────────────────────────────────────────────────
        st.markdown('<p class="bp-section-title">⬇️ Download Results</p>', unsafe_allow_html=True)

        st.download_button(
            label="📄 Download Prediction CSV",
            data=st.session_state.batch_prediction_downloadable_results or prediction_results_original.to_csv(index=False).encode("utf-8"),
            file_name="batch_prediction_results.csv",
            mime="text/csv",
            use_container_width=True,
        )

        st.markdown("---")
        with st.expander("View Complete Prediction Results", expanded=False):
            st.markdown('<p class="bp-section-title">Complete Prediction Results</p>', unsafe_allow_html=True)
            st.dataframe(
                prediction_results_original,
                use_container_width=True,
                hide_index=True,
            )

        # ── Interpretation card ──────────────────────────────────────────────
        st.markdown("---")
        st.markdown(
            """
            <div class="bp-card">
                <strong>Understanding Batch Prediction</strong><br><br>
                • Each transaction is evaluated independently by the Random Forest model.<br>
                • Fraud probability is derived from the classifier's confidence across all decision trees.<br>
                • Higher probability indicates greater fraud risk.<br>
                • Review suspicious transactions before taking action.
            </div>
            """,
            unsafe_allow_html=True,
        )

        # ── Performance note ─────────────────────────────────────────────────
        st.markdown(
            """
            <div class="bp-highlight">
                <div class="bp-highlight-title">Performance</div>
                Batch prediction allows financial institutions to process thousands of transactions
                within seconds while maintaining consistent prediction quality across every record.
            </div>
            """,
            unsafe_allow_html=True,
        )

    if validation_passed:
        st.markdown("---")
        st.markdown('<p class="bp-section-title">Dataset Preview</p>', unsafe_allow_html=True)
        st.dataframe(dataframe.head(5), use_container_width=True)
    elif validation_messages:
        st.markdown("---")
        st.error("Dataset validation failed. Please fix the issues above and re-upload the CSV.")


# ══════════════════════════════════════════════════════════════════════════════
# UPLOAD SECTION
# ══════════════════════════════════════════════════════════════════════════════

st.markdown(
    """
    <div class="bp-card">
        <strong>📋 Supported Dataset Schema</strong><br><br>
        <strong>Schema 1:</strong> Time, V1, V2, …, V28, Amount<br>
        <strong>Schema 2:</strong> Time, V1, V2, …, V28, Amount, Class<br><br>
        The Class column is optional. If present, it is ignored during prediction and retained only for reference.
        All 30 features (Time, V1–V28, Amount) are required for the Random Forest model to generate predictions.
    </div>
    """,
    unsafe_allow_html=True,
)

current_dataset = st.session_state.batch_prediction_uploaded_dataframe

if current_dataset is not None:
    dataset_summary = st.session_state.batch_prediction_dataset_summary or {}
    validation_messages = st.session_state.batch_prediction_validation_messages or {}
    validation_passed = bool(st.session_state.batch_prediction_validation_status)
    prediction_results = st.session_state.batch_prediction_results_dataframe
    prediction_metrics = st.session_state.batch_prediction_summary_metrics or {}
    prediction_completed = bool(st.session_state.batch_prediction_completed)
    class_exists = bool(dataset_summary.get("target_column_present", False))
    file_name = st.session_state.batch_prediction_file_name or "Unknown file"
    file_size_display = format_file_size(st.session_state.batch_prediction_file_size)
    prediction_state_text = st.session_state.get("prediction_state") or ("Prediction Complete" if prediction_completed else "Validation Complete")
    current_dataset_panel = st.empty()

    render_current_dataset_panel(current_dataset_panel, file_name, file_size_display, prediction_state_text)

    if st.button("Replace Dataset", use_container_width=True):
        replace_batch_dataset()

    render_dashboard(
        current_dataset_panel=current_dataset_panel,
        dataframe=current_dataset,
        validation_messages=validation_messages,
        dataset_summary=dataset_summary,
        validation_passed=validation_passed,
        prediction_results=prediction_results,
        prediction_metrics=prediction_metrics,
        prediction_completed=prediction_completed,
        class_exists=class_exists,
        file_name=file_name,
        file_size_display=file_size_display,
    )
else:
    st.markdown(
        """
        <div class="bp-highlight">
            <div class="bp-highlight-title">📂 Upload Transaction Data</div>
            Drag and drop a CSV file or click below to browse. The file must contain exactly 30 features
            (Time, V1–V28, Amount) matching the European Credit Card Dataset schema.
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader("Upload Transaction CSV", type=["csv"])

    if uploaded_file is None:
        st.markdown('<p class="bp-section-title">Summary Dashboard</p>', unsafe_allow_html=True)

        s1, s2, s3, s4, s5 = st.columns(5)
        for col, label in zip([s1, s2, s3, s4, s5], ["Rows", "Columns", "Memory Usage", "Missing Values", "Target Column"]):
            with col:
                st.markdown(
                    f'<div class="bp-metric-card"><div class="bp-metric-label">{label}</div><div class="bp-metric-value">--</div></div>',
                    unsafe_allow_html=True,
                )

        st.markdown("---")
        st.markdown('<p class="bp-section-title">Dataset Preview</p>', unsafe_allow_html=True)
        st.warning("Dataset preview will appear after a valid CSV upload.")
        st.dataframe([], use_container_width=True)
    else:
        try:
            df = pd.read_csv(uploaded_file)
            file_signature = (uploaded_file.name, uploaded_file.size)

            if st.session_state.get("batch_prediction_file_signature") != file_signature:
                st.session_state.pop("batch_prediction_results", None)
                st.session_state.pop("batch_prediction_metrics", None)
                st.session_state["batch_prediction_file_signature"] = file_signature
                st.session_state.batch_prediction_results_dataframe = None
                st.session_state.batch_prediction_summary_metrics = None
                st.session_state.batch_prediction_downloadable_results = None
                st.session_state.batch_prediction_completed = False

            uploaded_columns = list(df.columns)
            if not is_supported_transaction_dataset(uploaded_columns):
                st.error("❌ Invalid CSV Format")
                st.error("The uploaded file could not be recognized as a supported transaction dataset.")
                st.info(
                    "Please upload a CSV following one of the supported schemas:\n\n"
                    "Time, V1 ... V28, Amount\n\n"
                    "or\n\n"
                    "Time, V1 ... V28, Amount, Class"
                )
                st.stop()

            class_exists = "Class" in uploaded_columns
            missing_required_columns = [col for col in expected_base_columns if col not in uploaded_columns]
            order_is_correct = uploaded_columns == expected_base_columns or uploaded_columns == expected_columns_with_class
            is_not_empty = not df.empty
            total_missing_values = int(df.isnull().sum().sum())
            no_missing_values = total_missing_values == 0
            missing_per_column = df.isnull().sum()
            missing_values_by_column = {column: int(count) for column, count in missing_per_column.items() if int(count) > 0}

            validation_messages = {
                "missing_required_columns": missing_required_columns,
                "class_exists": class_exists,
                "order_is_correct": order_is_correct,
                "is_not_empty": is_not_empty,
                "no_missing_values": no_missing_values,
                "missing_values_by_column": missing_values_by_column,
            }

            # This prepared frame keeps future prediction input aligned with the model schema.
            prepared_prediction_df = df.drop(columns=["Class"], errors="ignore")

            schema_valid = len(missing_required_columns) == 0
            validation_passed = schema_valid and order_is_correct and is_not_empty and no_missing_values

            dataset_summary = {
                "rows": f"{df.shape[0]:,}",
                "columns": f"{df.shape[1]:,}",
                "memory_usage": f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB",
                "missing_values": f"{total_missing_values:,}",
                "target_column_present": class_exists,
            }

            st.session_state.batch_prediction_uploaded_dataframe = df
            st.session_state.batch_prediction_validation_status = validation_passed
            st.session_state.batch_prediction_dataset_summary = dataset_summary
            st.session_state.batch_prediction_validation_messages = validation_messages
            st.session_state.batch_prediction_file_name = uploaded_file.name
            st.session_state.batch_prediction_file_size = uploaded_file.size
            st.session_state.batch_prediction_file_signature = file_signature
            if not st.session_state.batch_prediction_completed:
                st.session_state["prediction_state"] = "Validation Complete"
            st.rerun()
                        
            
        except pd.errors.EmptyDataError:
            st.error("Unable to read CSV: the file is empty.")
        except pd.errors.ParserError:
            st.error("Unable to read CSV: invalid CSV format or malformed rows detected.")
        except UnicodeDecodeError:
            st.error("Unable to read CSV: unsupported file encoding. Please save as UTF-8 CSV.")
        except Exception as exc:
            st.error(f"Unexpected error while validating dataset: {exc}")

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    """
    <div class="bp-footer">
        <div class="bp-footer-title">Batch Prediction Module</div>
        Powered by Random Forest · Explainable AI Ready<br>
        Designed for educational purposes, portfolio presentation and practical fraud detection analysis.
    </div>
    """,
    unsafe_allow_html=True,
)
