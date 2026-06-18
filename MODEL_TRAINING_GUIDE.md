# Model Training Guide

This guide is for anyone pulling this branch who wants to train or retrain the models (Linear Regression, Random Forest, Neural Network) used for predicting annual interest rates.

---

## 1. Dataset Details
All three models are trained on the cash loans dataset:
- **Filename**: `Visit2  Level - 14 (Block 12) - particulars of cash loans payable by the household to institutional, non-institutional agencies as on the date of survey and transactions of loans.sav`
- **Format**: SPSS dataset (`.sav`)
- **Target Variable**: `annual_interest_rate` (log-transformed using `np.log1p` during training/evaluation, and inverted with `np.expm1` during prediction)

---

## 2. Models Overview

### A. Linear Regression (LR)
- **Path**: `src/creditrisk/models/lr/interest_prediction.py`
- **Features Used**: State, Credit Agency, Loan Purpose
- **Architecture**: Simple scikit-learn `LinearRegression` pipeline with One-Hot Encoding.
- **Artifacts Saved**: `interest_rate_pipeline.pkl`, `dropdowns.pkl`

### B. Random Forest (RF)
- **Path**: `src/creditrisk/models/rf/rf_interest_prediction.py`
- **Features Used**: State, Credit Agency, Loan Purpose, Is Loan Secured, Loan Tenure, Original Loan Amount
- **Architecture**: scikit-learn `RandomForestRegressor` (`n_estimators=200`) pipeline.
- **Artifacts Saved**: `rf_interest_rate_pipeline.pkl`, `rf_dropdowns.pkl`

### C. Neural Network (NN)
- **Path**: `src/creditrisk/models/nn/nn_interest_prediction.py`
- **Features Used**: State, Credit Agency, Loan Purpose, Is Loan Secured, Loan Tenure, Original Loan Amount
- **Architecture**: PyTorch MLP (`InterestRateNet`) with hidden layers `[256, 128, 64]`, Batch Normalization, and Dropout.
- **Hardware Support**: Automatically detects and uses GPU (via CUDA) if available, falling back to CPU for training. Inference always runs on CPU.
- **Artifacts Saved**: `nn_interest_rate_weights.pt`, `nn_config.pt`, `nn_preprocessor.pkl`, `nn_dropdowns.pkl`

---

## 3. How to Train the Models

### Step 1: Set Up the Environment
Make sure you have your dependencies synced using `uv`:
```bash
just setup
```

### Step 2: Run a Training Script
Run the training script of your choice from the project root:

- **For Linear Regression**:
  ```bash
  uv run python src/creditrisk/models/lr/interest_prediction.py
  ```
- **For Random Forest**:
  ```bash
  uv run python src/creditrisk/models/rf/rf_interest_prediction.py
  ```
- **For Neural Network**:
  ```bash
  uv run python src/creditrisk/models/nn/nn_interest_prediction.py
  ```

### Step 3: Deploying Artifacts
After training, the scripts save pickle (`.pkl`) and PyTorch (`.pt`) files in the current working directory. Move these artifacts to their respective model directories (`src/creditrisk/models/{lr,rf,nn}/`) so that the webapp predictors can read them.
