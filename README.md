# Programme Effectiveness & Causal Inference

An evaluation of whether candidate media training was associated with electoral outcomes. The goal was to identify what the data could support before recommending whether to re-examine programme spending.

The adjusted **OLS** model used **4,622 observations**. The training coefficient was **−0.0211** with **p = 0.426**. The proposed instrument yielded a first-stage **F = 0.007354**. The model found no statistically significant association, and the weak first stage did not support a reliable IV estimate. Covariate adjustment could not eliminate unobserved selection. I compared models, interpreted diagnostics and recommended reassessing the expenditure with stronger evidence. No savings or causal effect are established.

## Reproduce the diagnostic idea

Run `python3 synthetic_demo.py` (Python 3.10+, no dependencies). It uses seeded, fictional observations and contrasts ordinary least squares with a just-identified IV ratio and a first-stage F diagnostic. This illustrative example has one instrument and no controls. The historical study used a different, covariate-adjusted specification. The demo does not reproduce its coefficients. It excludes private candidate records, course material and full submissions.
