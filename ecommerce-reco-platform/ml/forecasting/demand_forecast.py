"""Forecast units with four observations per weekday and a chronological holdout."""
from datetime import date, timedelta
from statistics import mean

LOOKBACK_DAYS = 28
HOLDOUT_DAYS = 14
MIN_HISTORY = LOOKBACK_DAYS + HOLDOUT_DAYS


def forecast_units(sales: dict[date, int], first_sale: date, as_of: date, horizon: int) -> dict | None:
    if (as_of - first_sale).days + 1 < MIN_HISTORY:
        return None

    def project(cutoff: date, days: int) -> list[dict]:
        weekly_history = [[] for _ in range(7)]
        for offset in range(LOOKBACK_DAYS):
            day = cutoff - timedelta(days=offset)
            weekly_history[day.weekday()].append(sales.get(day, 0))
        return [
            {"date": day, "predicted_units": round(mean(weekly_history[day.weekday()]), 2)}
            for day in (cutoff + timedelta(days=offset) for offset in range(1, days + 1))
        ]

    training_end = as_of - timedelta(days=HOLDOUT_DAYS)
    holdout = project(training_end, HOLDOUT_DAYS)
    reference = mean(sales.get(training_end - timedelta(days=offset), 0) for offset in range(LOOKBACK_DAYS))
    points = project(as_of, horizon)
    return {
        "method": "weekday_average",
        "as_of": as_of,
        "points": points,
        "projected_units": round(sum(point["predicted_units"] for point in points), 2),
        "holdout_days": HOLDOUT_DAYS,
        "mae": round(mean(abs(point["predicted_units"] - sales.get(point["date"], 0)) for point in holdout), 2),
        "reference_mae": round(mean(abs(reference - sales.get(point["date"], 0)) for point in holdout), 2),
    }
