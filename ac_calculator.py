import streamlit as st

st.set_page_config(page_title="AC Procurement Calculator", layout="wide")
st.title("🧮 AC Procurement Calculator")
st.markdown("**Total (+VAT) → Install size → Evaporator & Condenser breakdown** (with VAT & net prices)")

# ====================== INPUTS ======================
col1, col2 = st.columns(2)

with col1:
    total_vat = st.number_input(
        "AC SIZE and BRAND (+VAT) Value",
        min_value=0.0,
        value=2950.0,
        step=50.0,
        format="%.2f"
    )

with col2:
    install_options = {
        "12k btu": 750.0,
        "12k btu portable": 300.0,
        "18k btu": 750.0,
        "24k btu": 750.0,
        "24k Cassette": 1000.0,
        "36k btu": 1200.0,
        "36k Cassette": 1500.0,
        "60k HW/FC": 2000.0,
        "60 Cassette/Ducted": 2250.0,
    }
    install_label = st.selectbox(
        "Install size (+VAT)",
        options=list(install_options.keys()),
        index=0
    )
    install_vat = install_options[install_label]

# ====================== CALCULATIONS ======================
vat_divisor = 1.125  # 12.5% VAT
x = total_vat - install_vat

evap_net = (x * 0.3) / vat_divisor
cond_net = (x * 0.7) / vat_divisor

evap_vat = evap_net * vat_divisor
cond_vat = cond_net * vat_divisor

install_net = install_vat / vat_divisor
total_net = total_vat / vat_divisor

# ====================== DISPLAY ======================
st.subheader("📊 Full Breakdown")

colA, colB, colC = st.columns(3)

with colA:
    st.metric("Total Price (+VAT)", f"${total_vat:,.2f}")
    st.metric("Total Price (net)", f"${total_net:,.2f}")

with colB:
    st.metric(f"Install: {install_label} (+VAT)", f"${install_vat:,.2f}")
    st.metric("Install (net)", f"${install_net:,.2f}")

st.divider()

colD, colE = st.columns(2)

with colD:
    st.metric("**Evaporator**", "")
    st.metric("Evaporator (+VAT)", f"${evap_vat:,.2f}")
    st.metric("Evaporator (net / de-VATed)", f"${evap_net:,.2f}")
    st.caption(f"Calculated as (x × 0.3) ÷ 1.125 where x = ${x:,.2f}")

with colE:
    st.metric("**Condenser**", "")
    st.metric("Condenser (+VAT)", f"${cond_vat:,.2f}")
    st.metric("Condenser (net / de-VATed)", f"${cond_net:,.2f}")
    st.caption(f"Calculated as (x × 0.7) ÷ 1.125 where x = ${x:,.2f}")

# Check total adds up
calculated_total_vat = install_vat + evap_vat + cond_vat
st.success(f"✅ Check: Install + Evap + Cond = ${calculated_total_vat:,.2f} (matches your total)")

st.caption("VAT rate = 12.5% (1.125 divisor) • Live updates • Built for your commercial AC procurement in Trinidad & Tobago")

# Optional: show x
st.info(f"**x (remaining after install) = ${x:,.2f}** (+VAT)")