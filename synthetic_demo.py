"""Independent illustration of how a weak first stage affects IV."""
from random import Random
from statistics import mean


def regression(x, y):
    mean_x = mean(x)
    centered = [v - mean_x for v in x]
    variance = sum(v * v for v in centered)
    slope = sum(a * b for a, b in zip(centered, y)) / variance
    intercept = mean(y) - slope * mean(x)
    residual = sum((b - intercept - slope * a) ** 2 for a, b in zip(x, y))
    return slope, slope ** 2 * variance / (residual / (len(x) - 2))


def example(strength):
    random = Random(21)
    z, x, y = [], [], []
    for _ in range(500):
        instrument, confounder = random.gauss(0, 1), random.gauss(0, 1)
        exposure = strength * instrument + confounder + random.gauss(0, 1)
        outcome = 0.5 * exposure + confounder + random.gauss(0, 1)
        z.append(instrument)
        x.append(exposure)
        y.append(outcome)
    first, statistic = regression(z, x)
    return {"ols": regression(x, y)[0], "first_stage_f": statistic,
            "iv": regression(z, y)[0] / first}


if __name__ == "__main__":
    for label, strength in [("weak", 0.01), ("strong", 0.8)]:
        print(label, {k: round(v, 3) for k, v in example(strength).items()})
