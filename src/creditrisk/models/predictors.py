from pathlib import Path
import pickle
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "interest_rate_model.pkl", "rb") as f:
    model = pickle.load(f)

with open(BASE_DIR / "interest_rate_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

with open(BASE_DIR / "dropdowns.pkl", "rb") as f:
    dropdowns = pickle.load(f)

def get_states():
    return dropdowns["states"]


def get_credit_agencies():
    return dropdowns["credit_agencies"]


def get_loan_purposes():
    return dropdowns["loan_purposes"]


def predict_interest_rate(
    state,
    credit_agency,
    loan_purpose
):
    input_df = pd.DataFrame({
        "State": [state],
        "credit_agency": [credit_agency],
        "loan_purpose": [loan_purpose]
    })

    encoded = encoder.transform(input_df)

    pred_log = model.predict(encoded)

    return float(np.expm1(pred_log)[0])