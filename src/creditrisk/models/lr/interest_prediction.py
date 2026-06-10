import pandas as pd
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

import numpy as np

# Create modeling dataset
model_df = df1[
    [
        "State",
        "credit_agency",
        "loan_purpose",
        "annual_interest_rate"
    ]
].copy()

# Convert categorical values to stripped strings and replace code '09'
model_df["State"] = model_df["State"].astype(object).str.strip()
model_df["credit_agency"] = model_df["credit_agency"].astype(object).str.strip().replace("09", "government")
model_df["loan_purpose"] = model_df["loan_purpose"].astype(object).str.strip()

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

model_df = model_df.dropna(
    subset=["annual_interest_rate"]
)

model_df["log_interest_rate"] = np.log1p(
    model_df["annual_interest_rate"]
)

X = model_df[
    [
        "State",
        "credit_agency",
        "loan_purpose"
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

from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(
    drop="first",
    handle_unknown="ignore"
)

X_train_encoded = encoder.fit_transform(X_train)
X_test_encoded = encoder.transform(X_test)

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(
    X_train_encoded,
    Y_train
)

pred_log = model.predict(X_test_encoded)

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

r2 = r2_score(
    actual_rate,
    pred_rate
)
rmse = np.sqrt(
    mean_squared_error(
        actual_rate,
        pred_rate
    )
)


print("RMSE:", rmse)
print("MAE:", mae)
print("R2:", r2)

import pickle

with open("interest_rate_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("interest_rate_encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

states = sorted(model_df["State"].unique())
credit_agencies = sorted(model_df["credit_agency"].unique())
loan_purposes = sorted(model_df["loan_purpose"].unique())

with open("dropdowns.pkl", "wb") as f:
    pickle.dump(
        {
            "states": states,
            "credit_agencies": credit_agencies,
            "loan_purposes": loan_purposes
        },
        f
    )

    

print(f"States: {len(states)}")
print(f"Credit Agencies: {len(credit_agencies)}")
print(f"Loan Purposes: {len(loan_purposes)}")



if __name__ == "__main__":
    print("Training complete.")
