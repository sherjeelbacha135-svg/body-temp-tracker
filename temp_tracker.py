import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Body Temperature Tracker", page_icon="🌡️", layout="centered")

# ---------- Helper functions ----------

def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def classify_temperature(temp_c):
    """Classify body temperature (in Celsius) into a health category."""
    if temp_c < 35.0:
        return "Hypothermia", "🥶", "#3B82F6"
    elif 35.0 <= temp_c < 37.3:
        return "Normal", "✅", "#22C55E"
    elif 37.3 <= temp_c < 38.0:
        return "Low-grade Fever", "🌤️", "#EAB308"
    elif 38.0 <= temp_c < 39.5:
        return "Fever", "🔥", "#F97316"
    elif 39.5 <= temp_c < 41.0:
        return "High Fever", "🚨", "#EF4444"
    else:
        return "Hyperthermia (Medical Emergency)", "☠️", "#991B1B"


# ---------- Session state for history ----------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------- UI ----------
st.title("🌡️ Human Body Temperature Tracker")
st.write("Enter a body temperature reading to check its status and log it.")

col1, col2 = st.columns([2, 1])

with col2:
    unit = st.radio("Unit", ["°C", "°F"], horizontal=True)

with col1:
    if unit == "°C":
        temp_input = st.number_input(
            "Body Temperature (°C)", min_value=25.0, max_value=45.0, value=37.0, step=0.1
        )
        temp_c = temp_input
    else:
        temp_input = st.number_input(
            "Body Temperature (°F)", min_value=77.0, max_value=113.0, value=98.6, step=0.1
        )
        temp_c = f_to_c(temp_input)

name = st.text_input("Name / Label (optional)", placeholder="e.g. Ali, Patient 1")

if st.button("Check Temperature", type="primary", use_container_width=True):
    status, emoji, color = classify_temperature(temp_c)
    temp_f = c_to_f(temp_c)

    st.markdown(
        f"""
        <div style="padding:20px; border-radius:12px; background-color:{color}22;
                    border:2px solid {color}; text-align:center;">
            <h2 style="color:{color}; margin:0;">{emoji} {status}</h2>
            <p style="font-size:18px; margin-top:8px;">
                {temp_c:.1f} °C &nbsp;|&nbsp; {temp_f:.1f} °F
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.session_state.history.append(
        {
            "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Name": name if name else "-",
            "Temp (°C)": round(temp_c, 1),
            "Temp (°F)": round(temp_f, 1),
            "Status": status,
        }
    )

# ---------- Reference table ----------
with st.expander("📋 Temperature Reference Ranges"):
    st.table(
        pd.DataFrame(
            {
                "Category": [
                    "Hypothermia",
                    "Normal",
                    "Low-grade Fever",
                    "Fever",
                    "High Fever",
                    "Hyperthermia",
                ],
                "Range (°C)": [
                    "< 35.0",
                    "35.0 – 37.2",
                    "37.3 – 37.9",
                    "38.0 – 39.4",
                    "39.5 – 40.9",
                    "≥ 41.0",
                ],
                "Range (°F)": [
                    "< 95.0",
                    "95.0 – 99.0",
                    "99.1 – 100.2",
                    "100.3 – 102.9",
                    "103.0 – 105.6",
                    "≥ 105.8",
                ],
            }
        )
    )

# ---------- History ----------
st.subheader("📜 Reading History")
if st.session_state.history:
    hist_df = pd.DataFrame(st.session_state.history)
    st.dataframe(hist_df, use_container_width=True, hide_index=True)

    st.line_chart(hist_df.set_index("Time")["Temp (°C)"])

    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()
else:
    st.info("No readings logged yet. Enter a temperature above and click **Check Temperature**.")

st.caption("⚠️ This tool is for informational purposes only and is not a substitute for professional medical advice.")
