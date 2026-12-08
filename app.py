import streamlit as st

st.set_page_config(page_title="Harvester Business Calculator", page_icon="🚜", layout="centered")

st.title("🚜 Harvester Business Calculator")
st.caption("Separate calculators for Tyre and Belt harvesters")

AREA_NAMES = [
    "Melupatla",
    "Krishnam Reddy Palli",
    "Kanga Nelluru",
    "Morampalli",
    "K.R Palli",
]

DEFAULT_RATES = {
    area: {"Tyre": 2900.0, "Belt": 3500.0}
    for area in AREA_NAMES
}

if "area_rates" not in st.session_state:
    st.session_state.area_rates = {
        area: values.copy() for area, values in DEFAULT_RATES.items()
    }

st.subheader("1. Set area-wise customer rates")
st.caption("Select an area and enter its hourly rates. The starting values are defaults; change them if that area's actual rates are different.")

with st.form("area_rates_form"):
    area_to_edit = st.selectbox("Choose area", AREA_NAMES)
    current = st.session_state.area_rates.get(
        area_to_edit, {"Tyre": 2900.0, "Belt": 3500.0}
    )
    col1, col2 = st.columns(2)
    with col1:
        tyre_rate = st.number_input(
            "Tyre rate (₹ / hour)",
            min_value=0.0,
            value=float(current["Tyre"]),
            step=50.0,
            key="edit_tyre_rate",
        )
    with col2:
        belt_rate = st.number_input(
            "Belt rate (₹ / hour)",
            min_value=0.0,
            value=float(current["Belt"]),
            step=50.0,
            key="edit_belt_rate",
        )
    save_rates = st.form_submit_button("Save rates for this area", use_container_width=True)
    if save_rates:
        st.session_state.area_rates[area_to_edit] = {
            "Tyre": tyre_rate,
            "Belt": belt_rate,
        }
        st.success(f"Rates saved for {area_to_edit}.")

st.divider()
st.subheader("2. Separate vehicle calculators")

def vehicle_calculator(vehicle_name):
    st.markdown(f"### 🚜 {vehicle_name} Harvester")
    selected_area = st.selectbox(
        f"{vehicle_name}: Select area",
        AREA_NAMES,
        key=f"{vehicle_name}_area",
    )
    saved_rate = st.session_state.area_rates[selected_area][vehicle_name]
    customer_rate = st.number_input(
        f"{vehicle_name}: Customer rate (₹ / hour)",
        min_value=0.0,
        value=float(saved_rate),
        step=50.0,
        key=f"{vehicle_name}_customer_rate",
    )
    hours = st.number_input(
        f"{vehicle_name}: Working hours",
        min_value=0.0,
        value=1.0,
        step=0.5,
        key=f"{vehicle_name}_hours",
    )
    col1, col2 = st.columns(2)
    with col1:
        agent_rate = st.number_input(
            f"{vehicle_name}: Agent amount (₹ / hour)",
            min_value=0.0,
            value=0.0,
            step=50.0,
            key=f"{vehicle_name}_agent",
        )
    with col2:
        owner_rate = st.number_input(
            f"{vehicle_name}: Owner amount (₹ / hour)",
            min_value=0.0,
            value=0.0,
            step=50.0,
            key=f"{vehicle_name}_owner",
        )

    if st.button(
        f"Calculate {vehicle_name} amount",
        type="primary",
        use_container_width=True,
        key=f"{vehicle_name}_calculate",
    ):
        if hours <= 0:
            st.error("Working hours must be greater than zero.")
        else:
            revenue = customer_rate * hours
            agent_total = agent_rate * hours
            owner_total = owner_rate * hours
            balance = revenue - agent_total - owner_total

            st.markdown(f"#### {vehicle_name} result — {selected_area}")
            st.metric("Customer revenue", f"₹{revenue:,.2f}")
            col1, col2 = st.columns(2)
            col1.metric("Agent payment", f"₹{agent_total:,.2f}")
            col2.metric("Owner amount", f"₹{owner_total:,.2f}")
            st.metric("Balance after agent and owner", f"₹{balance:,.2f}")
            st.caption(
                "Balance = Customer revenue − Agent payment − Owner amount. "
                "Other expenses are not deducted."
            )

tyre_tab, belt_tab = st.tabs(["🚜 Tyre Harvester", "🚜 Belt Harvester"])
with tyre_tab:
    vehicle_calculator("Tyre")
with belt_tab:
    vehicle_calculator("Belt")

with st.expander("View all area rates"):
    for area in AREA_NAMES:
        values = st.session_state.area_rates[area]
        st.write(
            f"**{area}** — Tyre: ₹{values['Tyre']:,.2f}/hour | "
            f"Belt: ₹{values['Belt']:,.2f}/hour"
        )

st.info(
    "Initial rates for every area are Tyre ₹2,900/hour and Belt ₹3,500/hour. "
    "These are editable starting values, not confirmed area-specific prices. "
    "This version keeps rate changes in the active Streamlit session; "
    "use a database for permanent storage across sessions and devices."
)
