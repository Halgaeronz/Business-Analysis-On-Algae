import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.image("misplaced_cover.jpg", use_container_width=True)
st.set_page_config(page_title="Misplaced Wealth - For Policymakers", layout="wide")
st.title("💰 MISPLACED WEALTH - Waste-to-Wealth For Policymakers")
st.markdown("### By **OLUYOMI ABAYOMI E. O.**")
st.markdown("**Data, Web3, Audio - Analyst | Business Acumen and Actuary Insight**")
st.write("Author of *Misplaced Wealth: The $10 Trillion The World Throws Away* | Follow The Money, Not The Smoke")

page = st.sidebar.radio("Go to:", ["📊 Dashboard", "📄 Business Plan For Government"])

if page == "📊 Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Global Loss / Year", "$10.5 Trillion")
    col2.metric("Nigeria Loss / Year", "$20 Billion")
    col3.metric("Africa Loss / Year", "$700 Billion")
    col4.metric("Spoilt Food Value", "₦28,000 / Bag")

    st.subheader("📊 Where Nigeria's $20B Is Leaking")
    data = pd.DataFrame({
        "Waste Stream": ["Spoilt Food", "Gas Flaring", "Sewage / Manure", "Plastic / PET", "Generator Smoke (CO2)", "Waste Heat"],
        "Hidden Wealth": ["BSF Protein + Biogas", "Electricity + CNG", "Bio-Fertilizer", "rPET + Bricks", "Algae + Carbon Credits", "Crop Drying + Power"],
        "Who Pays You": ["Poultry / Fish Farms", "Industrial Parks", "Agro-Dealers", "Bottling Plants", "ESG Buyers", "Agro Hubs"],
        "Value Score (1-10)": [10, 9, 9, 8, 8, 7]
    })
    st.dataframe(data, use_container_width=True)

    fig, ax = plt.subplots()
    ax.barh(data["Waste Stream"], data["Value Score (1-10)"], color="gold")
    ax.set_xlabel("Value Score")
    st.pyplot(fig)

    st.subheader("🧮 Policymaker Calculator: Your LGA / State")
    waste_type = st.selectbox("Choose Waste In Your Area", ["Spoilt Food (Market)", "Sewage / Poultry Manure", "Plastic / PET", "Gas Flaring", "Generator Smoke"])
    tons = st.slider("Tons Collected Per Month", 10, 5000, 100)
    tipping = st.slider("Tipping Fee You Charge (₦ per ton)", 0, 20000, 5000)
    product_price = st.slider("Product Selling Price (₦ per ton)", 10000, 200000, 80000)
    revenue = tons * tipping + tons * product_price
    jobs = int(tons / 10)
    c1, c2, c3 = st.columns(3)
    c1.metric("Monthly Revenue", f"₦{revenue:,.0f}")
    c2.metric("Jobs Created", f"{jobs}")
    c3.metric("Waste Diverted", f"{tons} tons")
    st.success(f"If your state collects {tons} tons of {waste_type}, you have a ₦{revenue:,.0f}/month business that creates {jobs} jobs.")

else:
    st.header("📄 BUSINESS PLAN: Waste-to-Wealth For Government - Lagos / Nigeria")
    st.write("**Vision:** Stop paying to dispose waste. Start getting paid to collect it and sell what it becomes.")

    st.subheader("1. The Problem (Your Book Ch.1-2)")
    st.write("- Nigeria loses $20B every year - spoilt tomatoes rot, gas is flared, sewage flows to river.")
    st.write("- Government pays for disposal + pays for disease + pays for flood + pays for imported fertilizer/feed.")
    st.write("- Same molecules, wrong place, wrong form, wrong time = Misplaced Wealth.")

    st.subheader("2. The Solution - Misplaced Wealth Rule #1")
    st.write("- **Old:** Waste Disposal = Cost. You PAY to clean.")
    st.write("- **New:** Asset Recovery = Income. You get PAID to collect (Tipping Fee $0 to +$45/ton) + you SELL the product.")
    st.write("- Traditional factory pays $200-$600/ton for raw material. You get it for FREE or get PAID to take it.")

    st.subheader("3. The Products - Waste to Cash Matrix")
    st.write("- Spoilt Food -> BSF Larvae + Biogas + Compost -> Poultry/Fish Farms (N28,000/bag math, Ch.22)")
    st.write("- Sewage/Manure -> Bio-Fertilizer + Struvite -> Agro-Dealers")
    st.write("- Plastic/PET -> rPET Pellets + Bricks -> Bottling Plants + Construction")
    st.write("- Gas Flaring (323B SCF/yr) -> Electricity + CNG -> Industrial Parks, Cold Rooms")
    st.write("- Generator Smoke -> Algae + Carbon Credits -> Spirulina Farms, ESG Buyers")

    st.subheader("4. Business Model - Last-Mile Aggregation (Ch.22B)")
    st.write("- **Phase 1:** 5 Small Hubs in Markets (Mile 12, Oyingbo etc.) - Collect spoilt food in 48hrs.")
    st.write("- **Phase 2:** 1 Big Processing Hub - BSF + Biogas + Compost.")
    st.write("- **Phase 3:** Hub-and-Spoke - Small hubs feed big hub. Tipping Fees + Product Sales + Carbon Credits.")
    st.write("- **Revenue:** Tipping Fees + B2B Offtake + Carbon Credits + Government Savings.")

    st.subheader("5. Money & Calculator")
    hubs = st.slider("How Many Collection Hubs?", 1, 20, 5)
    cost_per_hub = 500000
    total = hubs * cost_per_hub
    st.write(f"Cost for {hubs} hubs @ ₦500,000 each = **₦{total:,.0f}**")
    st.write("Payback: At 100 tons/month spoilt food, revenue from Tipping + BSF sales covers hub cost in < 4 months.")

    st.subheader("6. 3-Year Impact")
    tons = st.number_input("Tons Per Month Your LGA Can Collect", value=100)
    st.write(f"Year 1: {tons*12} tons diverted, {int(tons/10)*12} jobs")
    st.write(f"Year 2: {tons*24} tons diverted (if you double hubs)")
    st.write(f"Year 3: {tons*36} tons diverted - Cleaner city, cheaper food, new revenue.")

    st.subheader("7. The Ask To A Governor / Chairman")
    st.write("- Give us 1 market, 1 land for hub, and a Tipping Fee policy.")
    st.write("- We clean your city, create jobs, and turn your $20B loss into revenue.")
    st.write("- This is not Waste Management. This is Asset Recovery.")
    st.info("Founder: OLUYOMI ABAYOMI E. O. | Data, Web3, Audio - Analyst | Author of Misplaced Wealth & The Sound Is Live | github.com/Halgaeronz")
