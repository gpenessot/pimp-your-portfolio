"""Tests unitaires du feature engineering et du prétraitement."""

import pandas as pd
import pytest

from src.feature_engineering import (
    build_preprocessor,
    clean_raw_data,
    create_features,
    prepare_features_and_target,
)


@pytest.fixture
def sample_telco_df() -> pd.DataFrame:
    """Échantillon représentatif incluant les cas limites du dataset IBM Telco."""
    return pd.DataFrame(
        [
            {
                "customerID": "0001-TEST",
                "gender": "Female",
                "SeniorCitizen": 0,
                "Partner": "Yes",
                "Dependents": "No",
                "tenure": 0,
                "PhoneService": "Yes",
                "MultipleLines": "No",
                "InternetService": "Fiber optic",
                "OnlineSecurity": "No",
                "OnlineBackup": "No",
                "DeviceProtection": "No",
                "TechSupport": "No",
                "StreamingTV": "Yes",
                "StreamingMovies": "No",
                "Contract": "Month-to-month",
                "PaperlessBilling": "Yes",
                "PaymentMethod": "Electronic check",
                "MonthlyCharges": 80.0,
                "TotalCharges": " ",
                "Churn": "Yes",
            },
            {
                "customerID": "0002-TEST",
                "gender": "Male",
                "SeniorCitizen": 1,
                "Partner": "Yes",
                "Dependents": "Yes",
                "tenure": 110,
                "PhoneService": "Yes",
                "MultipleLines": "Yes",
                "InternetService": "DSL",
                "OnlineSecurity": "Yes",
                "OnlineBackup": "Yes",
                "DeviceProtection": "Yes",
                "TechSupport": "Yes",
                "StreamingTV": "No",
                "StreamingMovies": "No",
                "Contract": "Two year",
                "PaperlessBilling": "No",
                "PaymentMethod": "Bank transfer (automatic)",
                "MonthlyCharges": 65.0,
                "TotalCharges": "7150.0",
                "Churn": "No",
            },
            {
                "customerID": "0003-TEST",
                "gender": "Female",
                "SeniorCitizen": 0,
                "Partner": "No",
                "Dependents": "No",
                "tenure": 18,
                "PhoneService": "Yes",
                "MultipleLines": "No",
                "InternetService": "No",
                "OnlineSecurity": "No internet service",
                "OnlineBackup": "No internet service",
                "DeviceProtection": "No internet service",
                "TechSupport": "No internet service",
                "StreamingTV": "No internet service",
                "StreamingMovies": "No internet service",
                "Contract": "One year",
                "PaperlessBilling": "No",
                "PaymentMethod": "Mailed check",
                "MonthlyCharges": 20.0,
                "TotalCharges": "360.0",
                "Churn": "No",
            },
        ]
    )


def test_clean_raw_data_handles_blank_total_charges_without_mutating_input(
    sample_telco_df: pd.DataFrame,
) -> None:
    original_value = sample_telco_df.loc[0, "TotalCharges"]
    cleaned = clean_raw_data(sample_telco_df)

    assert sample_telco_df.loc[0, "TotalCharges"] == original_value
    assert cleaned.loc[0, "TotalCharges"] == pytest.approx(0.0)
    assert cleaned.loc[1, "TotalCharges"] == pytest.approx(7150.0)


def test_create_features_counts_internet_service_correctly(sample_telco_df: pd.DataFrame) -> None:
    cleaned = clean_raw_data(sample_telco_df)
    enriched = create_features(cleaned)

    # Row 0 : PhoneService + StreamingTV + InternetService(Fiber optic) = 3
    assert enriched.loc[0, "total_services"] == 3
    # Row 1 : Phone + MultipleLines + Security + Backup + DeviceProtection + TechSupport + DSL = 7
    assert enriched.loc[1, "total_services"] == 7
    # Row 2 : PhoneService uniquement (InternetService == "No") = 1
    assert enriched.loc[2, "total_services"] == 1


def test_create_features_handles_edge_tenures_without_nan(sample_telco_df: pd.DataFrame) -> None:
    cleaned = clean_raw_data(sample_telco_df)
    enriched = create_features(cleaned)

    assert enriched["tenure_segment"].isna().sum() == 0
    assert list(enriched["tenure_segment"]) == ["<1yr", ">5yr", "1-2yr"]
    assert list(enriched["internet_no_protection"]) == [1, 0, 0]
    assert list(enriched["senior_with_dependents"]) == [0, 1, 0]


def test_preprocessor_handles_unseen_categories_at_inference(sample_telco_df: pd.DataFrame) -> None:
    X, y = prepare_features_and_target(sample_telco_df)
    assert list(y) == [1, 0, 0]
    assert "customerID" not in X.columns
    assert "Churn" not in X.columns

    preprocessor = build_preprocessor(X.iloc[:2])
    X_train_encoded = preprocessor.fit_transform(X.iloc[:2])
    X_test_encoded = preprocessor.transform(X.iloc[2:])

    assert X_train_encoded.shape[1] == X_test_encoded.shape[1]
