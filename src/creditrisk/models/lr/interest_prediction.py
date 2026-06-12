
import pickle
import numpy as np
import pandas as pd

from sklearn.compose   import ColumnTransformer
from sklearn.linear_model   import LinearRegression
from sklearn.metrics        import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline       import Pipeline
from sklearn.preprocessing  import FunctionTransformer, OneHotEncoder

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

FEATURES = ["State", "credit_agency", "loan_purpose"]
TARGET   = "annual_interest_rate"


def load_and_clean(filepath: str) -> pd.DataFrame:
    """
    Load the SPSS file, rename columns, clean categoricals,
    and drop rows with missing target or missing features.
    """
    df = pd.read_spss(filepath).rename(columns=RENAME_MAP)

    
    for col in FEATURES:
        df[col] = df[col].astype(object).str.strip()


    df["credit_agency"] = df["credit_agency"].replace("09", "government")


    df = (
        df[FEATURES + [TARGET]]
        .replace("", np.nan)       
        .dropna()                  
    )

    return df




def log1p_transform(y):
    return np.log1p(y)

def expm1_inverse(y):
    return np.expm1(y)



def build_pipeline() -> Pipeline:

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "ohe",
                OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False),
                FEATURES,  
            )
        ],
        remainder="drop",   
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model",         LinearRegression()),
        ]
    )

    return pipeline

def evaluate(actual: np.ndarray, predicted: np.ndarray) -> dict:
    """Return MAE, RMSE, R² on the original (non-log) scale."""
    return {
        "MAE":  mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2":   r2_score(actual, predicted),
    }


def main():

    print("Loading data …")
    df = load_and_clean(RAW_FILE)
    print(f"  Rows after cleaning: {len(df):,}")

    X = df[FEATURES]
    y = log1p_transform(df[TARGET])   # log-transform the target

    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )


    print("Training pipeline …")
    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    pred_log  = pipeline.predict(X_test)
    pred_rate = expm1_inverse(pred_log)
    actual_rate = expm1_inverse(y_test.values)

    metrics = evaluate(actual_rate, pred_rate)
    print("\n── Evaluation (original interest-rate scale) ──")
    for name, val in metrics.items():
        print(f"  {name}: {val:.4f}")

    # 7-e  Save artefacts
    print("\nSaving artefacts …")

    with open("interest_rate_pipeline.pkl", "wb") as f:
        pickle.dump(pipeline, f)

    dropdowns = {
        "states":          sorted(df["State"].unique().tolist()),
        "credit_agencies": sorted(df["credit_agency"].unique().tolist()),
        "loan_purposes":   sorted(df["loan_purpose"].unique().tolist()),
    }
    with open("dropdowns.pkl", "wb") as f:
        pickle.dump(dropdowns, f)

    print(f"  States:          {len(dropdowns['states'])}")
    print(f"  Credit agencies: {len(dropdowns['credit_agencies'])}")
    print(f"  Loan purposes:   {len(dropdowns['loan_purposes'])}")
    print("\nTraining complete.")


if __name__ == "__main__":
    main()