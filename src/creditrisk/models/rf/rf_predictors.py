import os
from pathlib import Path
import pickle
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "rf_interest_rate_model.pkl", "rb") as f:
    model = pickle.load(f)

with open(BASE_DIR / "rf_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

with open(BASE_DIR / "rf_dropdowns.pkl", "rb") as f:
    dropdowns = pickle.load(f)

def predict_interest_rate_rf(
    state,
    credit_agency,
    loan_purpose,
    loan_tenure,
    original_loan_amount,
    is_loan_secured
):

    input_df = pd.DataFrame({
        "State": [state],
        "credit_agency": [credit_agency],
        "loan_purpose": [loan_purpose],
        "loan_tenure": [loan_tenure],
        "original_loan_amount": [original_loan_amount],
        "is_loan_secured": [is_loan_secured]
    })

    encoded = encoder.transform(input_df)

    pred_log = model.predict(encoded)

    return float(np.expm1(pred_log)[0])


def get_states():
    return dropdowns["states"]


def get_credit_agencies():
    return dropdowns["credit_agencies"]


def get_loan_purposes():
    return dropdowns["loan_purposes"]


def get_loan_tenures():
    return dropdowns["loan_tenures"]


def get_secured_options():

    return [
        ("1", "Yes"),
        ("2", "No")
    ]