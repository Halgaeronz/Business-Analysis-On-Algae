from analysis.growth import load_data, growth_analysis
from analysis.profit import profit_calculator
from analysis.future import future_prediction
from analysis.products import PRODUCTS

if __name__ == "__main__":
    df = load_data()
    print("Growth:", growth_analysis(df))
    print("Products:", list(PRODUCTS.keys()))
    print("Profit Test:", profit_calculator(100, 50000, 4500, 800))
    print("Future:", future_prediction(200000))
