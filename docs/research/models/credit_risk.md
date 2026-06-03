# Credit Risk Modeling: Housing Mortgage Loans Edition

Credit risk modeling in the housing mortgage sector is uniquely driven by the presence of high-value physical collateral (the property). Mortgage models form the bedrock of retail bank risk management, capital allocation under Basel frameworks, and accounting standards like IFRS 9 / CECL.

This guide explores the core components of mortgage risk modeling, the derivation of Expected Loss, and how banks use Logistic Regression to build mortgage credit scorecards.

---

## 1. Core Credit Risk Metrics for Mortgages

In mortgage lending, **PD**, **LGD**, and **EAD** are heavily influenced by property valuations, macroeconomic cycles (interest rates, housing market health), and borrower demographics.

### Probability of Default (PD)
* **Definition:** The likelihood that a mortgage borrower will fall into default (typically defined as 90+ days past due or foreclosure) within the next 12 months.
* **Mortgage Drivers:** Closely tied to the borrower's **Debt-Service Coverage Ratio (DSCR)** or Debt-to-Income (DTI), employment stability, and credit history. 
* **The "Double Trigger" Theory:** In mortgages, defaults rarely happen due to a single life event. They usually occur when a borrower experiences both an **ability-to-pay shock** (e.g., job loss, divorce) AND an **equity shock** (the home's market value drops below the outstanding loan balance).

### Loss Given Default (LGD)
* **Definition:** The net financial percentage lost by the lender if a mortgage defaults, calculated after the property is repossessed and sold.
* **Mortgage Drivers:** 
  * **Loan-to-Value (LTV) Ratio:** The single biggest driver of mortgage LGD. Lower LTV means more equity cushion for the bank.
  * **Liquidation Costs:** Foreclosure legal fees, property maintenance, real estate agent commissions, and the time value of money (the foreclosure process can take months or years).
* **Formula framework:** 
  $$\text{LGD} = \frac{\text{Outstanding Balance} - (\text{Property Sale Price} - \text{Foreclosure Costs})}{\text{Outstanding Balance}}$$

### Exposure at Default (EAD)
* **Definition:** The total gross dollar amount outstanding on the mortgage at the exact moment of default.
* **Mortgage Dynamics:** Unlike revolving credit cards, standard residential mortgages are amortizing term loans. EAD is highly predictable and generally decreases over time according to the amortization schedule. 
* **Risk Factors:** For flexible or "offset" mortgages (where borrowers can redraw prepaid amounts), EAD must incorporate a **Credit Conversion Factor (CCF)** to account for borrowers drawing down available funds right before experiencing distress.

---

## 2. Mortgage Expected Loss (EL)

Expected Loss represents the anticipated cost of doing business in a mortgage portfolio. It determines how loans are priced and how much capital must be set aside as provisions.

### The Expected Loss Formula

$$\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}$$

### Practical Mortgage Example
Consider a residential mortgage with the following parameters:
* **Original Loan Amount:** \$500,000
* **Current Amortized Balance (EAD):** \$450,000
* **Current Property Market Value:** \$500,000 (Current LTV = 90%)
* **Model-Estimated PD:** 2.0% (0.02)
* **Projected Property Haircut & Liquidation Costs:** The bank estimates that a distressed foreclosure sale will fetch 20% less than market value, and legal/carrying costs will add \$20,000.
  * *Expected Recovery:* $\$500,000 \times 0.80 - \$20,000 = \$380,000$
  * *Expected Net Loss:* $\$450,000 - \$380,000 = \$70,000$
  * *Loss Given Default (LGD):* $\$70,000 / \$450,000 = 15.56\%$ (0.1556)

**Calculate EL:**
$$\text{EL} = 0.02 \times 0.1556 \times \$450,000 = \$1,400.40$$

The bank's expected loss on this specific mortgage over the upcoming year is **\$1,400.40**.

---

## 3. Modeling Mortgage PD using Logistic Regression

Lenders rely heavily on **Logistic Regression** to build Application Scorecards (for new mortgage originations) and Behavioral Scorecards (for managing existing portfolios).

### The Mathematical Framework
Because mortgage default is a binary outcome ($Y = 1$ for default, $Y = 0$ for non-default), linear regression cannot be used. Logistic regression applies the **Logit link function** to ensure the model outputs a valid probability between 0 and 1.

The Log-Odds of a mortgage defaulting is expressed as:
$$\ln\left(\frac{p}{1-p}\right) = \beta_0 + \beta_1(\text{DTI}) + \beta_2(\text{LTV}) + \beta_3(\text{Credit Score}) + \beta_4(\text{Interest Rate Type})$$

To compute the actual Probability of Default ($p$), the formula is inverted:
$$p = \frac{1}{1 + e^{-(\beta_0 + \beta_1(\text{DTI}) + \beta_2(\text{LTV}) + \dots)}}$$

### Typical Mortgage Predictors & Data Transformations
Before running the regression, continuous risk factors are segmented using **Weight of Evidence (WoE)** to handle non-linear relationships. 

* **Loan-to-Value (LTV):** Risk does not scale linearly. An LTV shift from 50% to 60% changes risk very little, but a shift from 85% to 95% causes an exponential spike in default probability. WoE captures this curve perfectly.
* **Interest Rate Type (Categorical):** Fixed-rate vs. Adjustable-rate mortgages (ARMs). ARMs generally show higher WoE values (higher risk) during periods of rising interest rates.

---

## 4. Expected Loss (EL) vs. Unexpected Loss (UL) in Real Estate

Mortgage portfolios are highly sensitive to systemic economic shifts (e.g., a housing market crash or a recession).

| Feature | Expected Loss (EL) | Unexpected Loss (UL) |
| :--- | :--- | :--- |
| **Concept** | The baseline historical average mortgage loss under normal conditions. | Peak losses triggered by severe macroeconomic stress (e.g., systemic real estate crashes). |
| **Financial Treatment** | Covered directly by **Loan Loss Provisions** (e.g., accounted for in IFRS 9 / CECL models) and absorbed into mortgage interest rate pricing. | Covered by holding **Regulatory Capital** (Basel III/IV risk-weighted assets) to prevent bank insolvency during a crisis. |
| **Economic Drivers** | Individual borrower characteristics (slight income dips, localized property variations). | Systemic shocks (surging national unemployment, collapsing regional housing indexes, sharp interest rate hikes). |

---

## Summary of Mortgage Risk Workflow

1. **Origination & Data Ingestion:** Collect borrower details (income, credit history) and property details (appraised value, location).
2. **PD Evaluation:** Feed the metrics into the Logistic Regression scorecard to generate an individualized probability of default.
3. **LGD Adjustments:** Factor in local property indexes, indexing the property value against market trends to adjust the effective LTV.
4. **Portfolio Stress Testing:** Aggregate the $\text{PD} \times \text{LGD} \times \text{EAD}$ across thousands of loans. Simulate macroeconomic shocks (e.g., a 20% drop in home prices) to observe how quickly EL scales into UL, helping the bank maintain safe capital cushions.