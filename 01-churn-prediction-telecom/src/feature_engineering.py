"""Feature engineering et prétraitement pour la prédiction de churn."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

from src.config import BINARY_SERVICE_COLS, TARGET_COL


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Crée des features métier sans muter le DataFrame d'entrée.

    Args:
        df: DataFrame contenant les colonnes brutes du dataset Telco Churn.

    Returns:
        Copie du DataFrame enrichie de nouvelles features.
    """
    result = df.copy()

    # 1. Ratio prix mensuel / ancienneté (sensibilité au coût chez les nouveaux clients)
    result["price_tenure_ratio"] = result["MonthlyCharges"] / (result["tenure"] + 1)

    # 2. Engagement services : services binaires ("Yes") + accès Internet ("DSL" ou "Fiber optic")
    available_binary_cols = [col for col in BINARY_SERVICE_COLS if col in result.columns]
    binary_count = (result[available_binary_cols] == "Yes").sum(axis=1)
    has_internet = (result["InternetService"] != "No").astype(int)
    result["total_services"] = binary_count + has_internet

    # 3. Client Internet sans sécurité ni support technique (segment à fort churn)
    result["internet_no_protection"] = (
        (result["InternetService"] != "No")
        & (result["OnlineSecurity"] == "No")
        & (result["TechSupport"] == "No")
    ).astype(int)

    # 4. Segmentation de l'ancienneté (gère tenure == 0 et tenure > 100 sans NaN)
    result["tenure_segment"] = pd.cut(
        result["tenure"],
        bins=[-1, 12, 24, 60, float("inf")],
        labels=["<1yr", "1-2yr", "2-5yr", ">5yr"],
    )

    # 5. Senior avec personnes à charge
    result["senior_with_dependents"] = (
        (result["SeniorCitizen"] == 1) & (result["Dependents"] == "Yes")
    ).astype(int)

    return result


def clean_raw_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie les anomalies connues du CSV brut (compatible pandas 2.x et 3.x)."""
    cleaned = df.copy()
    # Dans le dataset IBM, les clients avec tenure == 0 ont un espace blanc dans TotalCharges
    cleaned["TotalCharges"] = pd.to_numeric(cleaned["TotalCharges"], errors="coerce").fillna(0.0)
    return cleaned


def prepare_features_and_target(
    df: pd.DataFrame,
    target_col: str = TARGET_COL,
) -> tuple[pd.DataFrame, pd.Series]:
    """Nettoie le dataset, extrait la cible et génère les features métier.

    L'encodage des variables catégorielles n'est volontairement PAS fait ici :
    il doit être fitté uniquement sur le jeu d'entraînement via `build_preprocessor`
    dans un Pipeline scikit-learn pour éviter tout data leakage et garantir le même
    schéma de colonnes en inférence API.
    """
    cleaned = clean_raw_data(df)
    y = (cleaned[target_col] == "Yes").astype(int)
    X = cleaned.drop(columns=[target_col, "customerID"], errors="ignore")
    X = create_features(X)
    return X, y


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Construit un ColumnTransformer prêt pour un Pipeline entraînement + inférence."""
    categorical_cols = X.select_dtypes(include=["object", "category", "string"]).columns.tolist()
    numerical_cols = [col for col in X.columns if col not in categorical_cols]

    return ColumnTransformer(
        transformers=[
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore", drop="if_binary", sparse_output=False),
                categorical_cols,
            ),
            ("num", "passthrough", numerical_cols),
        ],
        verbose_feature_names_out=False,
    )
