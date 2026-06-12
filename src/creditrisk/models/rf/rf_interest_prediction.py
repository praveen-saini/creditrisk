import pickle
import numpy as np
import pandas as pd

from sklearn.compose        import ColumnTransformer
from sklearn.ensemble       import RandomForestRegressor
from sklearn.metrics        import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline       import Pipeline
from sklearn.preprocessing  import OneHotEncoder

RAW_FILE = (
    "Visit2  Level - 14 (Block 12) - particulars of cash loans payable "
    "by the household to institutional, non-institutional agencies as on "
    "the date of survey and transactions of loans.sav"
)

RENAME_MAP = {
    "b12q2":  "year_of_borrowing",
    "b12q3":  "loan_remained_unpaid",
    "b12q4":  "original_loan_amount",
    "b12q5":  "credit_agency",
    "b12q6":  "lending_scheme",
    "b12q7":  "loan_tenure",
    "b12q8":  "interest_type",
    "b12q9":  "annual_interest_rate",
    "b12q10": "loan_purpose",
    "b12q11": "is_loan_secured",
    "b12q12": "amount_repaid",
    "b12q13": "amount_written_off",
    "b12q14": "outstanding_amount",
    "b12q15": "outstanding_amount_2018",
}

CATEGORICAL_FEATURES = [
    "State",
    "credit_agency",
    "loan_purpose",
    "is_loan_secured",
    "loan_tenure",
]

NUMERIC_FEATURES = [
    "original_loan_amount",
]

ALL_FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
TARGET = "annual_interest_rate"

def load_and_clean(filepath: str) -> pd.DataFrame:
    df = pd.read_spss(filepath).rename(columns=RENAME_MAP)

    for col in CATEGORICAL_FEATURES:
        df[col] = df[col].astype(object).str.strip()

    df["credit_agency"] = df["credit_agency"].replace("09", "government")

    df = df[ALL_FEATURES + [TARGET]].copy()

    df.replace("", np.nan, inplace=True)
    df.dropna(inplace=True)

    return df

def log1p_transform(y):   return np.log1p(y)
def expm1_inverse(y):     return np.expm1(y)

def build_pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "cat",
                OneHotEncoder(
                    drop="first",
                    handle_unknown="ignore",
                    sparse_output=False,
                ),
                CATEGORICAL_FEATURES,
            ),
            (
                "num",
                "passthrough",
                NUMERIC_FEATURES,
            ),
        ],
        remainder="drop",
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model",         RandomForestRegressor(
                                  n_estimators=200,
                                  random_state=42,
                                  n_jobs=-1,
                              )),
        ]
    )

    return pipeline

def evaluate(actual: np.ndarray, predicted: np.ndarray) -> dict:
    return {
        "MAE":  mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2":   r2_score(actual, predicted),
    }

def top_feature_importances(pipeline: Pipeline, n: int = 15) -> pd.Series:
    ohe      = pipeline.named_steps["preprocessor"].named_transformers_["cat"]
    cat_cols = ohe.get_feature_names_out(CATEGORICAL_FEATURES).tolist()
    all_cols = cat_cols + NUMERIC_FEATURES

    importances = pipeline.named_steps["model"].feature_importances_
    return (
        pd.Series(importances, index=all_cols)
        .sort_values(ascending=False)
        .head(n)
    )

def main():
    print("Loading data …")
    df = load_and_clean(RAW_FILE)
    print(f"  Rows after cleaning: {len(df):,}")

    X = df[ALL_FEATURES]
    y = log1p_transform(df[TARGET])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training Random Forest pipeline …")
    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    pred_rate   = expm1_inverse(pipeline.predict(X_test))
    actual_rate = expm1_inverse(y_test.values)

    metrics = evaluate(actual_rate, pred_rate)
    print("\n── Evaluation (original interest-rate scale) ──")
    for name, val in metrics.items():
        print(f"  {name}: {val:.4f}")

    print("\n── Top 15 feature importances ──")
    for feat, imp in top_feature_importances(pipeline).items():
        print(f"  {feat:<45} {imp:.4f}")

    print("\nSaving artefacts …")
    with open("rf_interest_rate_pipeline.pkl", "wb") as f:
        pickle.dump(pipeline, f)

    dropdowns = {
        "states":          sorted(df["State"].unique().tolist()),
        "credit_agencies": sorted(df["credit_agency"].unique().tolist()),
        "loan_purposes":   sorted(df["loan_purpose"].unique().tolist()),
        "loan_tenures":    sorted(df["loan_tenure"].unique().tolist()),
        "is_loan_secured": sorted(df["is_loan_secured"].unique().tolist()),
    }
    with open("rf_dropdowns.pkl", "wb") as f:
        pickle.dump(dropdowns, f)

    print(f"  States:          {len(dropdowns['states'])}")
    print(f"  Credit agencies: {len(dropdowns['credit_agencies'])}")
    print(f"  Loan purposes:   {len(dropdowns['loan_purposes'])}")
    print(f"  Loan tenures:    {len(dropdowns['loan_tenures'])}")
    print("\nRF training complete.")

if __name__ == "__main__":
    main()