import serial
import time
import altair as alt
import csv
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Switchgear Quality Dashboard",
    layout="wide"
)

st.title("Switchgear Quality Dashboard")
st.caption("Manufacturing Quality Prototype | Simulated Data")

# Load inspection records
df = pd.read_csv("inspections.csv")
def read_station(port):
    status = st.empty()

    try:
        status.info("Connecting to inspection station...")

        with serial.Serial(port, 9600, timeout=0.5) as arduino:
            time.sleep(2)
            arduino.reset_input_buffer()

            status.info("Ready! Press the physical PASS or FAIL button.")

            deadline = time.monotonic() + 15

            while time.monotonic() < deadline:
                message = arduino.readline().decode(
                    errors="ignore"
                ).strip()

                if message in ["PASS", "FAIL"]:
                    status.success(f"Station received: {message}")
                    return message

            status.warning("No button pressed. Try again.")
            return None

    except (serial.SerialException, OSError, ValueError) as error:
        status.error(f"USB connection error: {error}")
        return None
# Inspection logging
with st.sidebar:
    st.header("Log Inspection")

    with st.form("inspection_form", clear_on_submit=True):
        unit_id = st.text_input("Unit ID").strip().upper()

        inspection_type = st.radio(
            "Inspection Type",
            ["First inspection", "Retest"]
        )

        result = st.radio(
            "Result",
            ["PASS", "FAIL", "USB station"]
        )

        port = st.text_input("Arduino COM Port", value="COM3")

        defect = st.selectbox(
            "Defect (if failed)",
            ["Missing label", "Loose connection",
             "Incorrect component", "Other"]
        )

        submitted = st.form_submit_button("Save Inspection")

    if submitted:
        history = df[df["unit_id"] == unit_id]
        error = None

        if not unit_id:
            error = "Enter a unit ID."

        elif inspection_type == "First inspection":
            if not history.empty:
                error = "This unit already exists."
            else:
                attempt = 1

        else:
            if history.empty:
                error = "No previous inspection found."

            elif history.sort_values("attempt").iloc[-1]["result"] == "PASS":
                error = "This unit has already passed."

            else:
                attempt = int(history["attempt"].max()) + 1

        if not error and result == "USB station":
            result = read_station(port.strip())

            if result is None:
                error = "No inspection saved."

        if error:
            st.error(error)

        else:
            if result == "PASS":
                defect = ""

            with open("inspections.csv", "a+", newline="",
                      encoding="utf-8") as file:

                file.seek(0)
                contents = file.read()

                if contents and not contents.endswith("\n"):
                    file.write("\n")

                writer = csv.writer(file)
                writer.writerow([unit_id, attempt, result, defect])

            st.success(f"{unit_id} inspection saved!")

            df = pd.read_csv("inspections.csv")
# Separate first inspections from retests
first = df[df["attempt"] == 1]
retests = df[df["attempt"] > 1]

# Calculate quality metrics
total = len(first)
passed = len(first[first["result"] == "PASS"])
failed = len(first[first["result"] == "FAIL"])
fpy = (passed / total * 100) if total else 0

# Analyze defects
defects = first[first["result"] == "FAIL"]["defect"].value_counts()
top_defect = defects.idxmax() if not defects.empty else "None"

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Units Inspected", total)
col2.metric("First-Pass Yield", f"{fpy:.1f}%")
col3.metric("Initial Failures", failed)
col4.metric("Top Defect", top_defect)
# Latest inspection for each unit
latest = df.sort_values("attempt").drop_duplicates(
    subset="unit_id", keep="last"
)

# Calculate current quality performance
current_passed = len(latest[latest["result"] == "PASS"])
awaiting_rework = len(latest[latest["result"] == "FAIL"])

current_yield = (current_passed / total * 100) if total else 0
recovered = current_passed - passed

# Display additional metrics
st.subheader("Manufacturing Performance")

col5, col6, col7 = st.columns(3)

col5.metric("Yield Including Retests", f"{current_yield:.1f}%")
col6.metric("Awaiting Rework", awaiting_rework)
col7.metric("Units Recovered", recovered)

# Pareto defect analysis
st.subheader("Defect Pareto Analysis")

if not defects.empty:

    pareto = defects.rename_axis("Defect").reset_index(name="Count")

    pareto["Cumulative"] = (
        pareto["Count"].cumsum() / pareto["Count"].sum()
    )

    defect_order = pareto["Defect"].tolist()

    base = alt.Chart(pareto).encode(
        x=alt.X("Defect:N", sort=defect_order,
                axis=alt.Axis(labelAngle=0))
    )

    bars = base.mark_bar(color="#3B82F6").encode(
        y=alt.Y("Count:Q", title="Defect Count"),
        tooltip=["Defect", "Count"]
    )

    line = base.mark_line(
        color="#F59E0B", point=True
    ).encode(
        y=alt.Y(
            "Cumulative:Q",
            title="Cumulative Percentage",
            scale=alt.Scale(domain=[0, 1]),
            axis=alt.Axis(format=".0%")
        ),
        tooltip=[
            "Defect",
            alt.Tooltip("Cumulative:Q", format=".1%")
        ]
    )

    chart = alt.layer(bars, line).resolve_scale(
        y="independent"
    ).properties(height=320)

    st.altair_chart(chart, use_container_width=True)

    percentage = defects.iloc[0] / defects.sum() * 100

    st.info(
        f"Improvement opportunity: {top_defect} accounts for "
        f"{percentage:.1f}% of recorded first-inspection defects."
    )

else:
    st.success("No first-inspection defects recorded.")

# Display inspection history
st.subheader("Inspection History")
st.dataframe(df, hide_index=True)

st.subheader("Retest History")
st.dataframe(retests, hide_index=True)
