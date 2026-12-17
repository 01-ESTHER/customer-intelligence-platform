
# Generate customer propensity scores using the validated strict-retention model

from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# Locate the project and required model inputs
project_root = Path(__file__).resolve().parent.parent

features_path = (
    project_root / "data" / "processed" / "customer_features_built.pkl"
)

model_path = (
    project_root / "models" / "repeat_purchase_logistic_regression_strict.joblib"
)

output_path = (
    project_root / "data" / "processed" / "customer_scoring_output_strict.pkl"
)


def main():
    # Check that the required artifacts exist
    for path in [features_path, model_path]:
        if not path.is_file():
            raise FileNotFoundError(f"Required file not found: {path}")

    # Load reconstructed customer features and trained model
    customers = pd.read_pickle(features_path)
    model = joblib.load(model_path)

    # Validate customer identifiers
    if customers["customer_unique_id"].isna().any():
        raise ValueError("Customer identifiers contain missing values.")

    if not customers["customer_unique_id"].is_unique:
        raise ValueError("Duplicate customer identifiers found.")

    # Validate the model's required feature columns
    required_features = list(model.feature_names_in_)

    missing_features = [
        feature
        for feature in required_features
        if feature not in customers.columns
    ]

    if missing_features:
        raise ValueError(f"Missing model features: {missing_features}")

    # Generate probabilities using the model's fitted preprocessing pipeline
    probabilities = model.predict_proba(
        customers[required_features]
    )[:, 1]

    # Check that all predicted probabilities are valid
    if not np.isfinite(probabilities).all():
        raise ValueError("Model returned invalid probabilities.")

    if not np.all((probabilities >= 0) & (probabilities <= 1)):
        raise ValueError("Probabilities fall outside the valid range.")

    # Create a customer-level scoring dataset
    results = customers[
        ["customer_unique_id", "order_id"]
    ].copy()

    results["repeat_purchase_propensity_strict"] = probabilities

    # Save the results without replacing the original scoring dataset
    results.to_pickle(output_path)

    # Reload and verify the exported dataset
    saved_results = pd.read_pickle(output_path)

    pd.testing.assert_frame_equal(
        saved_results,
        results,
        check_exact=True
    )

    print("\nStrict Customer Scoring")
    print("-" * 40)
    print("Customers scored:", len(saved_results))
    print("Unique customers:", saved_results["customer_unique_id"].nunique())
    print(
        "Missing predictions:",
        saved_results["repeat_purchase_propensity_strict"].isna().sum()
    )
    print("Output file:", output_path)
    print("\nStrict customer scoring completed successfully.")


if __name__ == "__main__":
    main()
