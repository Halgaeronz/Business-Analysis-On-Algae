def future_prediction(current_monthly_profit, growth_percent_per_year=20, years=3):
    profit = current_monthly_profit
    results = []
    for year in range(1, years + 1):
        profit = profit * (1 + growth_percent_per_year / 100)
        results.append((year, profit, profit * 12))
    return results
