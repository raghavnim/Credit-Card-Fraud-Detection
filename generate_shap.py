import os
import joblib
import pandas as pd
import shap
import matplotlib.pyplot as plt

# ==========================================
# Configuration
# ==========================================
MODEL_PATH = "models/random_forest_model.pkl"
DATA_PATH = "test_csvs/performance/full_dataset.csv"
OUTPUT_DIR = "assets"

# Number of samples used for SHAP
# 500-1000 is enough for a dashboard
SAMPLE_SIZE = 500

# ==========================================
# Load Model
# ==========================================
print("Loading Random Forest model...")
model = joblib.load(MODEL_PATH)

# ==========================================
# Load Dataset
# ==========================================
print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

# Remove target column
X = df.drop(columns=["Class"])

# Random representative sample
if len(X) > SAMPLE_SIZE:
    X = X.sample(n=SAMPLE_SIZE, random_state=42)

print(f"Using {len(X)} samples for SHAP analysis.")

# ==========================================
# SHAP Explainer
# ==========================================
print("Computing SHAP values...")

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X)

# Compatible with old and new SHAP versions
if isinstance(shap_values, list):
    shap_values = shap_values[1]
elif len(shap_values.shape) == 3:
    shap_values = shap_values[:, :, 1]

# ==========================================
# Create Assets Folder
# ==========================================
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==========================================
# SHAP Summary Plot
# ==========================================
print("Saving SHAP summary plot...")

plt.figure(figsize=(11, 6))
shap.summary_plot(
    shap_values,
    X,
    show=False
)

plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_DIR, "shap_summary.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# ==========================================
# SHAP Feature Importance Bar Plot
# ==========================================
print("Saving SHAP feature importance plot...")

plt.figure(figsize=(10, 6))
shap.summary_plot(
    shap_values,
    X,
    plot_type="bar",
    show=False
)

plt.tight_layout()
plt.savefig(
    os.path.join(OUTPUT_DIR, "shap_bar.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("\n====================================")
print("SHAP plots generated successfully!")
print(f"Saved to: {OUTPUT_DIR}")
print(" - shap_summary.png")
print(" - shap_bar.png")
print("====================================")