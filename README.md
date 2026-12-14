# Programme Effectiveness & Causal Inference

An evaluation of whether candidate media training was associated with electoral outcomes. The goal was to identify what the data could support before recommending whether to re-examine programme spending.

The adjusted **OLS** model used **4,622 observations**. The training coefficient was **−0.0211** with **p = 0.426**. The proposed instrument yielded a robust first-stage statistic of **0.007354**. The model found no statistically significant association, and the weak first stage did not support a reliable IV estimate. Covariate adjustment could not eliminate unobserved selection. I compared models, interpreted diagnostics and recommended reassessing the expenditure with stronger evidence. No savings or causal effect are established.

## Historical specification and diagnostic chain

The outcome is log votes. The observational comparison adjusts for age, tenure, prior election status, electorate size and prior party vote share, with election-year fixed effects. The OLS table includes distance to city hall as a control, uses HC3 uncertainty, and reports a 95% interval of **[−0.073, 0.031]**. The report's covariate VIF check did not flag major collinearity. Neither adjustment nor a low VIF proves the absence of omitted confounders.

The 2SLS specification treats participation as endogenous and distance as the excluded instrument, conditional on controls and year. The robust first-stage row reports **partial R² 0.000002**, test statistic **0.007354**, and **p = 0.931662**. The report describes this as a first-stage F check. The underlying robust software output identifies its reference distribution as **χ²(1)**; it should not be read as a conventional homoskedastic F test. The robust IV point estimate has an extremely wide reported interval [−109.07, 100.62], consistent with very poor instrument relevance. A defensible exclusion restriction would still need substantive justification even if relevance improved.

```mermaid
flowchart LR
    A[Candidate election observations] --> B[Covariates and year effects]
    B --> C[HC3 OLS association]
    B --> D[First-stage instrument relevance]
    D --> E[Robust two-stage least squares]
    C --> F[Decision under uncertainty]
    E --> F
```

![Adjusted OLS coefficient and interval](ols-interval.svg)

The figure and [historical result table](historical-results.csv) use the saved report values, not the synthetic demonstration.

## Run the expanded diagnostic implementation

Install `python3 -m pip install -r requirements.txt` and run `python3 diagnostics.py`. The independent public implementation generates synthetic covariates and years, then runs the full controlled pattern (HC3 OLS, VIF, robust 2SLS and first-stage reference distribution). Use `--data approved.csv` for permitted input with the fields listed in `diagnostics.py`. It prints aggregate diagnostics only. Historical candidate rows and the original course submission are withheld. The public implementation does not recompute the historical coefficients from private data.

## Reproduce the diagnostic idea

Run `python3 synthetic_demo.py` (Python 3.10+, no dependencies). It uses seeded, fictional observations and contrasts ordinary least squares with a just-identified IV ratio and a first-stage F diagnostic. This illustrative example has one instrument and no controls. The historical study used a different, covariate-adjusted specification. The demo does not reproduce its coefficients. It excludes private candidate records, course material and full submissions.
