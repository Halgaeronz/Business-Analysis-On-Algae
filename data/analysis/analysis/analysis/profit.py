def profit_calculator(monthly_yield_kg, cost_per_month, selling_price_per_kg, processing_cost_per_kg=0):
    revenue = monthly_yield_kg * selling_price_per_kg
    total_cost = cost_per_month + (monthly_yield_kg * processing_cost_per_kg)
    profit = revenue - total_cost
    margin = (profit / revenue) * 100 if revenue > 0 else 0
    return revenue, profit, margin

def break_even_months(setup_cost=450000, monthly_profit=200000):
    return setup_cost / monthly_profit if monthly_profit > 0 else None
