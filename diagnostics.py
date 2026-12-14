"""Portable OLS/IV diagnostic with controls and year effects for permitted data.

Uses synthetic inputs by default. Synthetic results are not historical estimates.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from linearmodels.iv import IV2SLS
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

CONTROLS = "age + tenure + previous_election + electorate + prior_share + C(year)"
COLUMNS = ["log_votes", "participation", "instrument", "age", "tenure",
           "previous_election", "electorate", "prior_share", "year"]


def analyse(data):
    data = data.loc[:, COLUMNS].dropna()
    ols = smf.ols(f"log_votes ~ participation + instrument + {CONTROLS}", data=data).fit(cov_type="HC3")
    design = ols.model.exog
    columns = ols.model.exog_names
    vif = {name: variance_inflation_factor(design, i)
           for i, name in enumerate(columns) if name not in ("Intercept",) and not name.startswith("C(year)")}
    iv = IV2SLS.from_formula(
        f"log_votes ~ 1 + {CONTROLS} + [participation ~ instrument]", data=data
    ).fit(cov_type="robust")
    stage = iv.first_stage.diagnostics.loc["participation"]
    return {
        "n": int(ols.nobs),
        "ols_hc3": dict(coefficient=float(ols.params.participation),
                        p_value=float(ols.pvalues.participation),
                        interval=ols.conf_int().loc["participation"].tolist()),
        "vif": vif,
        "iv_robust": dict(coefficient=float(iv.params.participation),
                          interval=iv.conf_int().loc["participation"].tolist()),
        "first_stage": {key: (str(value) if key == "f.dist" else float(value))
                        for key, value in stage.items()},
    }


def synthetic(n=500, seed=21):
    rng = np.random.default_rng(seed)
    instrument, confounding, noise = rng.normal(size=(3, n))
    age = rng.integers(25, 70, n)
    previous = rng.binomial(1, .4, n)
    participate = (0.03 * instrument + .6 * confounding + rng.normal(size=n) > 0).astype(int)
    return pd.DataFrame(dict(log_votes=4 + .25 * participate + .04 * age + confounding + noise,
                             participation=participate, instrument=instrument, age=age,
                             tenure=rng.integers(0, 15, n), previous_election=previous,
                             electorate=rng.uniform(1000, 100000, n), prior_share=rng.uniform(.02, .25, n),
                             year=rng.choice([2005, 2009, 2013, 2017, 2021], n)))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path)
    args = cli.parse_args()
    result = analyse(pd.read_csv(args.data) if args.data else synthetic())
    print(json.dumps({"input": "caller supplied" if args.data else "synthetic", **result}, indent=2))
