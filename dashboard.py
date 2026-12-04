import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Algae Business - Nigeria", layout="wide")

# ==========================================
# SELAR ACCESS GATE (APP-1: APRIL 10 RULE)
# ==========================================
APP_ID = "app-1"
SELAR_PRODUCT_URL = "https://selar.com"  # Replace with your exact Selar product link

if "authenticated_app1" not in st.session_state:
    st.session_state.authenticated_app1 = False

if not st.session_state.authenticated_app1:
    st.title("🔒 Algae Business Analysis - Nigeria")
    st.markdown("### By **OLUYOMI ABAYOMI E. O.**")
    st.info("This interactive dashboard and full Spirulina business plan require a Selar access password.")

    user_pass = st.text_input("Enter your Selar Access Password:", type="password").strip()

    if st.button("Unlock App"):
        valid_passwords = st.secrets.get("passwords", {}).get(APP_ID, [])
        if user_pass and user_pass in valid_passwords:
            st.session_state.authenticated_app1 = True
            st.rerun()
        else:
            st.error("Invalid password for this app. Please check your Selar receipt or purchase access below.")

    st.markdown(f"👉 **[Purchase Access on Selar]({SELAR_PRODUCT_URL})**")
    st.stop()

# ==========================================
# MAIN APP CONTENT (UNLOCKED)
# ==========================================
st.title("🌿 Algae Business Analysis - Nigeria")
st.markdown("### By **OLUYOMI ABAYOMI E. O.**")
st.markdown("**Data, Web3, Audio - Analyst | Business Acumen and Actuary Insight**")
st.write("Author of *The Sound Is Live* | github.com/Halgaeronz")

page = st.sidebar.radio("Go to:", ["📊 Dashboard", "📄 Business Plan"])

# --- DATA ---
products = pd.DataFrame({
    "Product": ["Spirulina Powder", "Fish Feed", "Biofertilizer", "Omega-3 Oil", "Cosmetics", "Biofuel"],
    "Price (₦/kg)": [25000, 12000, 8000, 45000, 30000, 2500],
    "Processing (₦/kg)": [8000, 4000, 2000, 15000, 10000, 1800],
    "Demand": ["High", "Very High", "High", "Medium", "Medium", "Low"]
})
products["Profit/kg"] = products["Price (₦/kg)"] - products["Processing (₦/kg)"]

if page == "📊 Dashboard":
    st.subheader("📊 All Products Comparison")
    st.dataframe(products, use_container_width=True)

    fig, ax = plt.subplots()
    ax.bar(products["Product"], products["Profit/kg"], color="green")
    plt.xticks(rotation=20, ha="right")
    ax.set_ylabel("Profit per kg (₦)")
    st.pyplot(fig)

    st.subheader("💰 Product Profit Calculator")
    choice = st.selectbox("Choose Product", products["Product"])
    row = products[products["Product"] == choice].iloc[0]
    yield_kg = st.slider("Monthly Yield (kg)", 10, 1000, 100)
    farm_cost = st.slider("Monthly Farm Cost (₦)", 10000, 500000, 50000)
    revenue = yield_kg * row["Price (₦/kg)"]
    cost = farm_cost + yield_kg * row["Processing (₦/kg)"]
    profit = revenue - cost
    margin = (profit / revenue * 100) if revenue else 0
    c1, c2, c3 = st.columns(3)
    c1.metric("Revenue", f"₦{revenue:,.0f}")
    c2.metric("Profit", f"₦{profit:,.0f}")
    c3.metric("Margin", f"{margin:.1f}%")

    st.subheader("🔮 Future Prediction")
    growth = st.slider("Yearly Growth %", 0, 100, 20)
    for y in [1,2,3]:
        future = profit * ((1 + growth/100) ** y)
        st.write(f"Year {y}: ₦{future:,.0f} profit / month if growth {growth}%")

else:
    # BUSINESS PLAN PAGE
    st.header("📄 BUSINESS PLAN: Spirulina & Algae Wealth - Lagos, Nigeria")
    st.write("**Vision:** Turn algae - the green on pond walls that farmers wash away - into Nigeria's highest-profit health food and fish feed business.")

    st.subheader("1. The Problem")
    st.write("- Fish farmers pay high price for imported feed. Price spikes in lockdown proved it.")
    st.write("- Spirulina farmers wash algae away, losing free protein.")
    st.write("- Nigeria imports what it can grow in Lagos ponds.")

    st.subheader("2. The Solution")
    st.write("- Grow Spirulina in 18ft x 12ft ponds (same size as your 5 catfish ponds).")
    st.write("- Product 1: Spirulina Powder - ₦25,000/kg, Profit ₦17,000/kg (BEST).")
    st.write("- Product 2: Fish Feed (Algae-based) - ₦12,000/kg, Very High Demand.")
    st.write("- Product 3: Biofertilizer - for farmers, cheap to make.")

    st.subheader("3. Why It Wins - Your Proof")
    st.dataframe(products, use_container_width=True)
    st.success("At 800kg Spirulina: Revenue ₦20,000,000, Profit ₦13,550,000/month, Margin 67.8%. Biofuel at same 800kg makes almost nothing. Data proves Spirulina > Biofuel.")

    st.subheader("4. Business Model")
    st.write("- **Phase 1 (Month 1-3):** Pilot - 1 Pond, 100kg/month. Test market in Lagos.")
    st.write("- **Phase 2 (Month 4-6):** Scale - 5 Ponds, 500kg/month. Supply fish farms + health shops.")
    st.write("- **Phase 3 (Month 7-12):** Factory - 800kg+/month. Add Omega-3 & Cosmetics.")
    st.write("- **Revenue:** Direct sales + B2B to feed mills + Online (Selar).")
    st.write("- **Raw Material Advantage (Misplaced Wealth Rule):** Algae grows on sunlight + wastewater nutrients = near-zero cost.")

    st.subheader("5. Money Needed To Start")
    start_cost = st.slider("Your Starting Budget (₦)", 100000, 5000000, 500000)
    ponds = st.slider("How Many Ponds?", 1, 10, 2)
    cost_per_pond = 150000
    total_start = ponds * cost_per_pond
    st.write(f"Cost for {ponds} ponds @ ₦150,000 each = **₦{total_start:,.0f}**")
    if start_cost >= total_start:
        st.success(f"Your budget ₦{start_cost:,.0f} covers it! Remaining ₦{start_cost - total_start:,.0f} for drying + packaging.")
    else:
        st.warning(f"You need ₦{total_start - start_cost:,.0f} more. Start with 1 pond first.")

    st.subheader("6. 3-Year Forecast")
    monthly_profit = st.number_input("Enter Your Monthly Profit From Calculator (₦)", value=1355000)
    for y in [1,2,3]:
        st.write(f"Year {y}: ₦{monthly_profit * 12 * y:,.0f} total profit if you keep same monthly profit (no growth).")

    st.subheader("7. The Ask")
    st.write("- For Investor: We need ₦750,000 for 5 ponds + dryer. Payback in < 3 months at 100kg/month Spirulina.")
    st.write("- For Government / Policymaker: Support algae hubs, not just waste disposal. This is Asset Recovery.")
    st.info("Founder: OLUYOMI ABAYOMI E. O. | Data, Web3, Audio - Analyst | Author of The Sound Is Live & Misplaced Wealth | github.com/Halgaeronz")
    st.write("© 2026 Oluyomi Abayomi")
