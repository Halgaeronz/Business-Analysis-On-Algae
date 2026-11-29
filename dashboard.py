import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

PRODUCTS = {
    "raw": {"name": "Raw Algae", "market": "Fish farms", "price_per_kg": 1500, "processing_cost_per_kg": 500},
    "fish_feed": {"name": "Fish Feed", "market": "Fish farmers", "price_per_kg": 3500, "processing_cost_per_kg": 1200},
    "fertilizer": {"name": "Bio Fertilizer", "market": "Crop farmers", "price_per_kg": 4500, "processing_cost_per_kg": 1500},
    "spirulina": {"name": "Spirulina Powder", "market": "Health shops", "price_per_kg": 25000, "processing_cost_per_kg": 8000},
    "cosmetics": {"name": "Cosmetics / Skincare", "market": "Beauty brands", "price_per_kg": 18000, "processing_cost_per_kg": 6000},
    "biofuel": {"name": "Biofuel", "market": "Energy", "price_per_kg": 2500, "processing_cost_per_kg": 1800},
}

def profit_calculator(yield_kg, monthly_cost, price, processing):
    revenue = yield_kg * price
    cost = monthly_cost + yield_kg * processing
    profit = revenue - cost
    margin = (profit / revenue * 100) if revenue else 0
    return revenue, profit, margin

def future_prediction(profit, growth=20, years=3):
    out = []
    p = profit
    for y in range(1, years+1):
        p = p * (1 + growth/100)
        out.append((y, p, p*12))
    return out

df = pd.DataFrame({
    "day": [0,2,4,6,8,10,12,14],
    "biomass_g_per_L": [0.2,0.5,0.9,1.4,2.0,2.7,3.3,3.8]
})
initial = df['biomass_g_per_L'].iloc[0]
final = df['biomass_g_per_L'].iloc[-1]
days = df['day'].iloc[-1]
growth_rate = (final-initial)/days

st.set_page_config(page_title="Algae Business Dashboard", layout="wide")
st.title("🌿 Algae Business Analysis - Nigeria")
st.markdown("### By **OLUYOMI ABAYOMI E. O. (Hz)**")
st.write("Lead Audio Systems Engineer | Quantitative Data Analyst | Author of *The Sound Is Live* | github.com/Halgaeronz")
st.write("Growth, Products, Profit, Margin, Farming vs Commercializing & Future")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Initial Biomass", f"{initial} g/L")
col2.metric("Final Biomass", f"{final} g/L")
col3.metric("Days", f"{days}")
col4.metric("Growth Rate", f"{growth_rate:.3f} g/L/day")

st.subheader("📈 Algae Growth Over Time")
fig, ax = plt.subplots()
ax.plot(df['day'], df['biomass_g_per_L'], marker='o', color='green', linewidth=2)
ax.set_xlabel("Day")
ax.set_ylabel("Biomass (g/L)")
ax.set_title("Algae Growth Curve")
ax.grid(True)
st.pyplot(fig)

st.subheader("🌾 Farming vs Commercializing")
st.write("**Farming =** Grow and sell raw algae. Low cost, low profit. **Commercializing =** Process into products. Higher cost, much higher profit.")
st.info("Winner for Nigeria: Start with Farming + Fish Feed, then upgrade to Spirulina & Fertilizer.")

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

st.subheader("📊 All Products Comparison")
rows = []
for k, v in PRODUCTS.items():
    rev, prof, mar = profit_calculator(100, 50000, v['price_per_kg'], v['processing_cost_per_kg'])
    rows.append({"Product": v['name'], "Price/kg": v['price_per_kg'], "Profit (100kg)": prof, "Margin %": round(mar,1)})
st.dataframe(pd.DataFrame(rows), use_container_width=True)

st.subheader("🔮 Future Prediction (3 Years)")
growth = st.slider("Yearly Growth %", 5, 50, 20)
future = future_prediction(profit, growth, 3)
for year, m_profit, y_profit in future:
    st.write(f"Year {year}: ₦{m_profit:,.0f} /month → ₦{y_profit:,.0f} /year")
st.success("Conclusion: Algae is profitable in Nigeria if you process it, not just grow it. Best start: Fish Feed + Fertilizer. Best scale-up: Spirulina.")
