import pickle
import pandas as pd
import numpy as np

with open("interest_rate_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("interest_rate_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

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