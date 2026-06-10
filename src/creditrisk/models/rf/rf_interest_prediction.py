import pandas as pd
import numpy as np

df1 = pd.read_spss("Visit2  Level - 14 (Block 12) - particulars of cash loans payable by the household to institutional, non-institutional agencies as on the date of survey and transactions of loans.sav")


df1 = df1.rename(columns={
    "b12q2": "year_of_borrowing",
    "b12q3": "loan_remained_unpaid",
    "b12q4": "original_loan_amount",
    "b12q5": "credit_agency",
    "b12q6": "lending_scheme",
    "b12q7": "loan_tenure",
    "b12q8": "interest_type",
    "b12q9": "annual_interest_rate",
    "b12q10": "loan_purpose",
    "b12q11": "is_loan_secured",
    "b12q12": "amount_repaid",
    "b12q13": "amount_written_off",
    "b12q14": "outstanding_amount",
    "b12q15": "outstanding_amount_2018"
})
model_df = df1[
    [
        "State",
        "credit_agency",
        "loan_purpose",
        "loan_tenure",
        "original_loan_amount",
        "is_loan_secured",
        "annual_interest_rate"
    ]
].copy()

model_df = model_df.dropna(
    subset=[
        "annual_interest_rate",
        "loan_tenure",
        "original_loan_amount",
        "is_loan_secured"
    ]
)

model_df = model_df[
    model_df["credit_agency"].notna()
]

model_df = model_df[
    model_df["credit_agency"] != ""
]

model_df = model_df[
    model_df["loan_purpose"].notna()
]

model_df = model_df[
    model_df["loan_purpose"] != ""
]
model_df["log_interest_rate"] = np.log1p(
    model_df["annual_interest_rate"]
)

X = model_df[
    [
        "State",
        "credit_agency",
        "loan_purpose",
        "loan_tenure",
        "original_loan_amount",
        "is_loan_secured"
    ]
]

Y = model_df["log_interest_rate"]


from sklearn.model_selection import train_test_split

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=42
)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

categorical_features = [
    "State",
    "credit_agency",
    "loan_purpose",
    "loan_tenure",
    "is_loan_secured"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(
                drop="first",
                handle_unknown="ignore"
            ),
            categorical_features
        )
    ],
    remainder="passthrough"
)


X_train_encoded = preprocessor.fit_transform(
    X_train
)

X_test_encoded = preprocessor.transform(
    X_test
)

from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)


model.fit(
    X_train_encoded,
    Y_train
)

pred_log = model.predict(
    X_test_encoded
)

pred_rate = np.expm1(pred_log)

actual_rate = np.expm1(Y_test)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

mae = mean_absolute_error(
    actual_rate,
    pred_rate
)

rmse = np.sqrt(
    mean_squared_error(
        actual_rate,
        pred_rate
    )
)

r2 = r2_score(
    actual_rate,
    pred_rate
)

print("RMSE:", rmse)
print("MAE:", mae)
print("R2:", r2)

import pickle

with open("rf_interest_rate_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("rf_encoder.pkl", "wb") as f:
    pickle.dump(preprocessor, f)

states = sorted(model_df["State"].unique())

credit_agencies = sorted(
    model_df["credit_agency"].unique()
)

loan_purposes = sorted(
    model_df["loan_purpose"].unique()
)

loan_tenures = sorted(
    model_df["loan_tenure"].unique()
)

with open("rf_dropdowns.pkl", "wb") as f:
    pickle.dump(
        {
            "states": states,
            "credit_agencies": credit_agencies,
            "loan_purposes": loan_purposes,
            "loan_tenures": loan_tenures
        },
        f
    )

print("RF model saved.")




