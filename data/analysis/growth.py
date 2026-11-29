import pandas as pd
import numpy as np

def load_data(path="data/algae_growth.csv"):
    return pd.read_csv(path)

def growth_analysis(df):
    initial = df['biomass_g_per_L'].iloc[0]
    final = df['biomass_g_per_L'].iloc[-1]
    days = df['day'].iloc[-1] - df['day'].iloc[0]
    growth_rate = (final - initial) / days
    return {'initial': initial, 'final': final, 'days': days, 'growth_rate': growth_rate}

def predict_future(final_biomass, growth_rate, current_day, future_day):
    return final_biomass + (growth_rate * (future_day - current_day))
