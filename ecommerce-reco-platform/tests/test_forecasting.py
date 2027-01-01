from datetime import date, timedelta

from ml.forecasting.demand_forecast import MIN_HISTORY, forecast_units


def test_weekday_forecast_matches_a_repeating_pattern_with_zero_sale_days():
    first = date(2026, 1, 5)
    as_of = first + timedelta(days=MIN_HISTORY - 1)
    sales = {first + timedelta(days=offset): 7 for offset in range(MIN_HISTORY) if offset % 7 == 0}
    result = forecast_units(sales, first, as_of, 7)
    assert result["mae"] == 0
    assert result["reference_mae"] > 0
    assert [point["predicted_units"] for point in result["points"]] == [7, 0, 0, 0, 0, 0, 0]


def test_short_history_has_no_projection():
    first = date(2026, 1, 5)
    assert forecast_units({first: 1}, first, first + timedelta(days=40), 7) is None
