
# Validate the saved strict-retention model and customer scoring output

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import unittest


PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "repeat_purchase_logistic_regression_strict.joblib"
)

FEATURES_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "customer_features_built.pkl"
)

SCORES_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "customer_scoring_output_strict.pkl"
)


class TestStrictCustomerScoring(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Load the saved model and customer datasets once
        cls.model = joblib.load(MODEL_PATH)
        cls.features = pd.read_pickle(FEATURES_PATH)
        cls.scores = pd.read_pickle(SCORES_PATH)

    def test_required_features_available(self):
        # Check that all trained model features exist in the input
        required = list(self.model.feature_names_in_)

        self.assertEqual(len(required), 9)
        self.assertTrue(
            set(required).issubset(self.features.columns)
        )

    def test_customer_scoring_coverage(self):
        # Check that all customers have unique IDs and valid scores
        self.assertEqual(len(self.features), 78100)
        self.assertEqual(len(self.scores), 78100)

        self.assertTrue(
            self.scores["customer_unique_id"].is_unique
        )

        self.assertFalse(
            self.scores["repeat_purchase_propensity_strict"]
            .isna()
            .any()
        )

    def test_probability_range(self):
        # Check that exported probabilities are valid
        probabilities = self.scores[
            "repeat_purchase_propensity_strict"
        ].to_numpy()

        self.assertTrue(np.isfinite(probabilities).all())
        self.assertTrue(
            np.all((probabilities >= 0) & (probabilities <= 1))
        )

    def test_saved_model_reproduces_scores(self):
        # Recompute predictions and compare with exported scores
        required = list(self.model.feature_names_in_)

        predicted = self.model.predict_proba(
            self.features[required]
        )[:, 1]

        expected = self.features[
            ["customer_unique_id"]
        ].merge(
            self.scores[
                [
                    "customer_unique_id",
                    "repeat_purchase_propensity_strict"
                ]
            ],
            on="customer_unique_id",
            how="left",
            validate="one_to_one"
        )

        np.testing.assert_allclose(
            predicted,
            expected["repeat_purchase_propensity_strict"].to_numpy(),
            rtol=0,
            atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()
