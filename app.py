import streamlit as st

st.set_page_config(page_title="Real Estate Deal Analyzer", layout="wide")
st.title("🏡 Real Estate Deal Analyzer")
st.markdown("Input your property metrics below to determine if the flip is a good deal.")
st.markdown("---")

# Main 2-Column Layout matching your screenshot
left_col, right_col = st.columns(2)

with left_col:
    st.header("Deal Core Metrics")
    arv = st.number_input("After Repair Value ($)", value=850000.0, step=1000.0, format="%.2f")
    purchase_price = st.number_input("Purchase Price ($)", value=500000.0, step=1000.0, format="%.2f")
    rehab_cost = st.number_input("Rehab Cost ($)", value=245000.0, step=1000.0, format="%.2f")
    
    st.header("Fixed & Misc Costs")
    commission = st.number_input("Commission ($)", value=43750.0, step=100.0, format="%.2f")
    closing_cost_buy = st.number_input("Closing Cost - Buy ($)", value=8000.0, step=100.0, format="%.2f")
    closing_cost_sell = st.number_input("Closing Cost - Sell ($)", value=8000.0, step=100.0, format="%.2f")
    misc_holding = st.number_input("Insurance, Utilities, Staging, Misc ($)", value=4000.0, step=100.0, format="%.2f")

with right_col:
    st.header("Financing Metrics")
    months_held = st.number_input("Months Purchase to Sell/Close", value=4.0, step=0.5, format="%.2f")
    
    st.header("Hard Money Loan")
    hm_borrowed = st.number_input("$ Hard Money Borrowed", value=450000.0, step=1000.0, format="%.2f")
    hm_interest_rate = st.number_input("Hard Money Interest Rate (%)", value=8.50, step=0.1, format="%.2f")
    hm_points = st.number_input("Hard Money Points (%)", value=0.50, step=0.1, format="%.2f")
    
    st.header("Other Financing")
    other_borrowed = st.number_input("Other Source Borrowed ($)", value=250000.0, step=1000.0, format="%.2f")
    other_interest_rate = st.number_input("Non-Hard Money Interest Rate (%)", value=0.00, step=0.1, format="%.2f")

# --- Mathematical Logic Behind the Metrics ---
# Interest = Borrowed * (Rate / 100) * (Months / 12)
hm_interest_cost = hm_borrowed * (hm_interest_rate / 100.0) * (months_held / 12.0)
hm_points_cost = hm_borrowed * (hm_points / 100.0)
other_interest_cost = other_borrowed * (other_interest_rate / 100.0) * (months_held / 12.0)

total_financing_cost = hm_interest_cost + hm_points_cost + other_interest_cost
total_borrowed = hm_borrowed + other_borrowed

total_expenses = (purchase_price + rehab_cost + commission + 
                  closing_cost_buy + closing_cost_sell + misc_holding + total_financing_cost)
net_profit = arv - total_expenses
projected_profit_pct = (net_profit / purchase_price) * 100 if purchase_price > 0 else 0

# --- Outputs & Tables ---
st.markdown("---")
st.markdown("### 📊 Deal Analysis")

if net_profit > 0 and projected_profit_pct >= 12.0:
    st.success(f"🟢 **GOOD DEAL:** Projected Profit is **${net_profit:,.2f}** ({projected_profit_pct:.2f}% ROI). Meets your 12% goal!")
elif net_profit > 0:
    st.warning(f"⚠️ **MARGINAL DEAL (PROCEED WITH CAUTION):** The deal is profitable (${net_profit:,.2f}), but the return percentage ({projected_profit_pct:.2f}%) falls short of your 12% goal.")
else:
    st.error(f"🔴 **BAD DEAL (NO GO):** This deal is projected to lose **${abs(net_profit):,.2f}**. Do not proceed under these terms.")

st.markdown("### 📋 Line Item Breakdown")
st.table({
    "Metric": [
        "After Repair Value (ARV)", "Commission", "Closing Cost - Buy", "Closing Costs - Sell",
        "Insurance, Utilities, Staging, Misc", "Financing Cost", "Rehab Cost", "Purchase Price", "Total Amount Borrowed"
    ],
    "Value": [
        f"${arv:,.2f}", f"(${commission:,.2f})", f"(${closing_cost_buy:,.2f})", f"(${closing_cost_sell:,.2f})",
        f"(${misc_holding:,.2f})", f"(${total_financing_cost:,.2f})", f"(${rehab_cost:,.2f})", f"${purchase_price:,.2f}", f"${total_borrowed:,.2f}"
    ]
})
