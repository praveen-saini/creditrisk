import pickle
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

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

EPOCHS     = 200
BATCH_SIZE = 256
LR         = 3e-4
HIDDEN     = [256, 128, 64]
DROPOUT    = 0.2
GRAD_CLIP  = 1.0


def load_and_clean(filepath):
    df = pd.read_spss(filepath).rename(columns=RENAME_MAP)

    for col in CATEGORICAL_FEATURES:
        df[col] = df[col].astype(object).str.strip()

    df["credit_agency"] = df["credit_agency"].replace("09", "government")

    df = df[ALL_FEATURES + [TARGET]].copy()
    df.replace("", np.nan, inplace=True)
    df.dropna(inplace=True)

    return df


def build_preprocessor():
    return ColumnTransformer(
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
                StandardScaler(),
                NUMERIC_FEATURES,
            ),
        ],
        remainder="drop",
    )


class InterestRateNet(nn.Module):

    def __init__(self, input_dim):
        super().__init__()

        layers = []
        prev = input_dim
        for hidden_size in HIDDEN:
            layers.append(nn.Linear(prev, hidden_size))
            layers.append(nn.BatchNorm1d(hidden_size))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(DROPOUT))
            prev = hidden_size

        layers.append(nn.Linear(prev, 1))

        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x).squeeze(1)


def to_tensor(array):
    return torch.tensor(array, dtype=torch.float32)


def evaluate(actual, predicted):
    return {
        "MAE":  mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2":   r2_score(actual, predicted),
    }


def train_model(model, train_loader, optimizer, criterion, device):
    model.train()
    total_loss = 0.0
    for X_batch, y_batch in train_loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)
        optimizer.zero_grad()
        preds = model(X_batch)
        loss  = criterion(preds, y_batch)
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), GRAD_CLIP)
        optimizer.step()
        total_loss += loss.item() * len(y_batch)
    return total_loss / len(train_loader.dataset)


def eval_model(model, loader, criterion, device):
    model.eval()
    total_loss = 0.0
    with torch.no_grad():
        for X_batch, y_batch in loader:
            X_batch, y_batch = X_batch.to(device), y_batch.to(device)
            preds = model(X_batch)
            total_loss += criterion(preds, y_batch).item() * len(y_batch)
    return total_loss / len(loader.dataset)


def predict_all(model, loader, device):
    model.eval()
    all_preds = []
    with torch.no_grad():
        for X_batch, _ in loader:
            X_batch = X_batch.to(device)
            all_preds.append(model(X_batch).cpu().numpy())
    return np.concatenate(all_preds)


def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    print("Loading data ...")
    df = load_and_clean(RAW_FILE)
    print(f"  Rows after cleaning: {len(df):,}")

    X = df[ALL_FEATURES]
    y = np.log1p(df[TARGET].values)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train, test_size=0.1, random_state=42
    )

    print(f"  Train: {len(X_train):,}  Val: {len(X_val):,}  Test: {len(X_test):,}")

    preprocessor = build_preprocessor()
    X_train_enc = preprocessor.fit_transform(X_train).astype(np.float32)
    X_val_enc   = preprocessor.transform(X_val).astype(np.float32)
    X_test_enc  = preprocessor.transform(X_test).astype(np.float32)

    train_ds = TensorDataset(to_tensor(X_train_enc), to_tensor(y_train))
    val_ds   = TensorDataset(to_tensor(X_val_enc),   to_tensor(y_val))
    test_ds  = TensorDataset(to_tensor(X_test_enc),  to_tensor(y_test))

    train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True)
    val_loader   = DataLoader(val_ds,   batch_size=BATCH_SIZE)
    test_loader  = DataLoader(test_ds,  batch_size=BATCH_SIZE)

    input_dim = X_train_enc.shape[1]
    model     = InterestRateNet(input_dim).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=1e-4)
    criterion = nn.MSELoss()
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", patience=8, factor=0.5
    )

    print(f"\nModel architecture:\n{model}\n")
    print(f"Input dimension: {input_dim}")
    total_params = sum(p.numel() for p in model.parameters())
    print(f"Total parameters: {total_params:,}")

    print("\nTraining ...")
    best_val_loss  = float("inf")
    best_state     = None
    patience_count = 0
    EARLY_STOP     = 20

    for epoch in range(1, EPOCHS + 1):
        train_loss = train_model(model, train_loader, optimizer, criterion, device)
        val_loss   = eval_model(model, val_loader, criterion, device)
        scheduler.step(val_loss)

        if val_loss < best_val_loss:
            best_val_loss  = val_loss
            best_state     = {k: v.clone() for k, v in model.state_dict().items()}
            patience_count = 0
        else:
            patience_count += 1

        if epoch % 10 == 0:
            print(f"  Epoch {epoch:3d}/{EPOCHS}  train_loss={train_loss:.4f}  val_loss={val_loss:.4f}")

        if patience_count >= EARLY_STOP:
            print(f"  Early stopping at epoch {epoch}")
            break

    model.load_state_dict(best_state)

    pred_log  = predict_all(model, test_loader, device)
    pred_rate = np.expm1(pred_log)
    actual_rate = np.expm1(y_test)

    metrics = evaluate(actual_rate, pred_rate)
    print("\n-- Evaluation (original interest-rate scale) --")
    for name, val in metrics.items():
        print(f"  {name}: {val:.4f}")

    print("\nSaving artefacts ...")
    torch.save(model.state_dict(), "nn_interest_rate_weights.pt")
    torch.save({"input_dim": input_dim, "hidden": HIDDEN, "dropout": DROPOUT}, "nn_config.pt")

    with open("nn_preprocessor.pkl", "wb") as f:
        pickle.dump(preprocessor, f)

    dropdowns = {
        "states":          sorted(df["State"].unique().tolist()),
        "credit_agencies": sorted(df["credit_agency"].unique().tolist()),
        "loan_purposes":   sorted(df["loan_purpose"].unique().tolist()),
        "loan_tenures":    sorted(df["loan_tenure"].unique().tolist()),
        "is_loan_secured": sorted(df["is_loan_secured"].unique().tolist()),
    }
    with open("nn_dropdowns.pkl", "wb") as f:
        pickle.dump(dropdowns, f)

    print(f"  States:          {len(dropdowns['states'])}")
    print(f"  Credit agencies: {len(dropdowns['credit_agencies'])}")
    print(f"  Loan purposes:   {len(dropdowns['loan_purposes'])}")
    print(f"  Loan tenures:    {len(dropdowns['loan_tenures'])}")
    print("\nNN training complete.")


if __name__ == "__main__":
    main()