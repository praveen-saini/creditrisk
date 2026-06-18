from pathlib import Path
import pickle
import numpy as np
import pandas as pd

import torch
import torch.nn as nn


BASE_DIR = Path(__file__).resolve().parent

config = torch.load(
    BASE_DIR / "nn_config.pt",
    map_location="cpu"
)

with open(BASE_DIR / "nn_preprocessor.pkl", "rb") as f:
    preprocessor = pickle.load(f)

with open(BASE_DIR / "nn_dropdowns.pkl", "rb") as f:
    dropdowns = pickle.load(f)

class InterestRateNet(nn.Module):

    def __init__(self, input_dim):

        super().__init__()

        layers = []
        prev = input_dim

        for hidden_size in config["hidden"]:

            layers.append(
                nn.Linear(prev, hidden_size)
            )

            layers.append(
                nn.BatchNorm1d(hidden_size)
            )

            layers.append(
                nn.ReLU()
            )

            layers.append(
                nn.Dropout(config["dropout"])
            )

            prev = hidden_size

        layers.append(
            nn.Linear(prev, 1)
        )

        self.network = nn.Sequential(*layers)

    def forward(self, x):

        return self.network(x).squeeze(1)

model = InterestRateNet(
    config["input_dim"]
)

model.load_state_dict(
    torch.load(
        BASE_DIR / "nn_interest_rate_weights.pt",
        map_location="cpu"
    )
)

model.eval()


def get_states_nn():
    return dropdowns["states"]


def get_credit_agencies_nn():
    return dropdowns["credit_agencies"]


def get_loan_purposes_nn():
    return dropdowns["loan_purposes"]


def get_loan_tenures_nn():
    return dropdowns["loan_tenures"]


def get_is_loan_secured_nn():
    return dropdowns["is_loan_secured"]


def predict_interest_rate_nn(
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

    encoded = preprocessor.transform(
        input_df
    ).astype(np.float32)

    tensor = torch.tensor(
        encoded,
        dtype=torch.float32
    )

    with torch.no_grad():

        pred_log = model(
            tensor
        ).item()

    return float(
        np.expm1(pred_log)
    )