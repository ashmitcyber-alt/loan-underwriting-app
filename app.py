import streamlit as st

# Title & description
st.title("💳 Loan Underwriting Tool")
st.markdown("### SME Credit Assessment Tool")

# Layout
col1, col2 = st.columns(2)

with col1:
    gst = st.number_input("Monthly GST Sales (₹)", min_value=0, step=10000)
    
    business_type = st.selectbox(
        "Business Type",
        ["manufacturing", "retail", "wholesale"]
    )

with col2:
    cibil = st.slider("CIBIL Score", 300, 900, 700)
    overdue = st.number_input("Overdue Amount (₹)", min_value=0, step=1000)
    existing_emi = st.number_input("Existing EMI (₹)", min_value=0, step=1000)

st.markdown("---")

# Button
if st.button("🚀 Evaluate Loan"):

    decision = "Approved"
    flags = []

    # --- Hard Rules ---
    if gst < 150000:
        decision = "Rejected"
        reason = "Low GST"

    elif cibil < 700:
        decision = "Rejected"
        reason = "Low CIBIL"

    elif overdue > 5000:
        decision = "Rejected"
        reason = "High overdue"

    else:
        # --- Soft Flags ---
        if gst < 200000:
            flags.append("GST in borderline range")

        if overdue > 0:
            flags.append("Existing overdue present")

        # --- Income Calculation ---
        if business_type == "manufacturing":
            margin = 0.20
        elif business_type == "retail":
            margin = 0.15
        else:
            margin = 0.10

        income = gst * margin

        # --- FOIR ---
        max_emi_capacity = income * 0.6 - existing_emi

        if max_emi_capacity <= 0:
            decision = "Rejected"
            reason = "Insufficient repayment capacity"

        else:
            # --- Risk ---
            if cibil > 750:
                risk = "Low Risk ✅"
                interest = 12
            else:
                risk = "Moderate Risk ⚠️"
                interest = 15

            multiplier = 15
            loan_amount = max_emi_capacity * multiplier

            if len(flags) > 0:
                decision = "Review"

    # --- OUTPUT ---
    st.subheader("📊 Decision")

    if decision == "Rejected":
        st.error(f"❌ Rejected - {reason}")

    else:
        if decision == "Approved":
            st.success("✅ Approved")
        else:
            st.warning("⚠️ Needs Review")

        st.markdown("### 📈 Underwriting Summary")

        st.write(f"**Estimated Income:** ₹{income:,.0f}")
        st.write(f"**Max EMI Capacity:** ₹{max_emi_capacity:,.0f}")
        st.write(f"**Risk Category:** {risk}")
        st.write(f"**Interest Rate:** {interest}%")
        st.write(f"**Eligible Loan Amount:** ₹{loan_amount:,.0f}")

        if len(flags) > 0:
            st.markdown("### ⚠️ Risk Flags")
            for f in flags:
                st.warning(f)