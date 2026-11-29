import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analysis.growth import load_data, growth_analysis
from analysis.products import PRODUCTS
from analysis.profit import profit_calculator
from analysis.future import future_prediction

st.set_page_config(page_title="Algae Business Dashboard", layout="wide")
st.title("🌿 Algae Business Analysis - Nigeria")
st.write("Growth, Products, Profit, Margin, Farming vs Commercializing & Future")

df = load_data()
analysis = growth_analysis(df)

# Top stats
col1, col2, col3, col4 = st.columns(4)
col1.metric("Initial Biomass", f"{analysis['initial']} g/L")
col2.metric("Final Biomass", f"{analysis['final']} g/L")
col3.metric("Days", f"{analysis['days']}")
col4.metric("Growth Rate", f"{analysis['growth_rate']:.3f} g/L/day")

# Growth Chart
st.subheader("📈 Algae Growth Over Time")
fig, ax = plt.subplots()
ax.plot(df['day'], df['biomass_g_per_L'], marker='o', color='green', linewidth=2)
ax.set_xlabel("Day")
ax.set_ylabel("Biomass (g/L)")
ax.set_title("Algae Growth Curve")
ax.grid(True)
st.pyplot(fig)

# Farming vs Commercializing
st.subheader("🌾 Farming vs Commercializing")
st.write("**Farming =** Grow and sell raw algae. Low cost, low profit. **Commercializing =** Process into products. Higher cost, much higher profit.")
st.info("Winner for Nigeria: Start with Farming + Fish Feed, then upgrade to Spirulina & Fertilizer.")

# Product Profit Calculator
st.subheader("💰 Product Profit Calculator")
product_key = st.selectbox("Choose Product", list(PRODUCTS.keys()), format_func=lambda x: PRODUCTS[x]['name'])
p = PRODUCTS[product_key]
st.write(f"**Market:** {p['market']} | **Price:** ₦{p['price_per_kg']:,} /kg | **Processing:** ₦{p['processing_cost_per_kg']:,} /kg")

monthly_yield = st.slider("Monthly Yield (kg)", 10, 1000, 100)
monthly_cost = st.slider("Monthly Farm Cost (₦)", 10000, 500000, 50000)

revenue, profit, margin = profit_calculator(monthly_yield, monthly_cost, p['price_per_kg'], p['processing_cost_per_kg'])

c1, c2, c3 = st.columns(3)
c1.metric("Revenue", f"₦{revenue:,.0f}")
c2.metric("Profit", f"₦{profit:,.0f}")
c3.metric("Margin", f"{margin:.1f}%")

# Product Comparison Table
st.subheader("📊 All Products Comparison")
rows = []
for k, v in PRODUCTS.items():
    rev, prof, mar = profit_calculator(100, 50000, v['price_per_kg'], v['processing_cost_per_kg'])
    rows.append({"Product": v['name'], "Price/kg": v['price_per_kg'], "Profit (100kg)": prof, "Margin %": round(mar,1)})
st.dataframe(pd.DataFrame(rows), use_container_width=True)

# Future Prediction
st.subheader("🔮 Future Prediction (3 Years)")
growth = st.slider("Yearly Growth %", 5, 50, 20)
future = future_prediction(profit, growth, 3)
for year, m_profit, y_profit in future:
    st.write(f"Year {year}: ₦{m_profit:,.0f} /month → ₦{y_profit:,.0f} /year")

st.success("Conclusion: Algae is profitable in Nigeria if you process it, not just grow it. Best start: Fish Feed + Fertilizer. Best scale-up: Spirulina.")
