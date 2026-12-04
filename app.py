from src.ecg_signals import load_ecg_segment
from src.visualization import plot_ecg
import streamlit as st
from src.ecg_library import (
    load_ecg_library,
    get_ecg_names
)

st.set_page_config(
    page_title="ECG Explorer",
    page_icon="❤️",
    layout="wide"
)

# Load ECG information
library = load_ecg_library()
ecg_names = get_ecg_names(library)

# Sidebar navigation
with st.sidebar:
    st.title("ECG Explorer")
    st.divider()

    st.subheader("ECG Library")

    selected_key = st.radio(
        "Select an ECG rhythm:",
        options=list(ecg_names.keys()),
        format_func=lambda key: ecg_names[key]
    )

    st.divider()
    st.caption("Educational ECG learning platform")

# Selected ECG
ecg = library[selected_key]

st.title(ecg["name"])
st.subheader("Real ECG Recording")

st.caption(
    "Demonstration: MIT-BIH record 100. "
    "This recording has not yet been mapped "
    "to the selected rhythm category."
)

try:
    time, signal, fs, lead = load_ecg_segment(
        record_name="100",
        start_time=0,
        duration=10
    )

    fig = plot_ecg(time, signal, lead)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Sampling Frequency", f"{fs:g} Hz")

    with col2:
        st.metric("Duration", "10 seconds")

    with col3:
        st.metric("ECG Lead", lead)

except Exception as error:
    st.error("Unable to load ECG recording.")
    st.exception(error)


# Classification
if ecg["classification"] == "Normal rhythm":
    st.success(ecg["classification"])
elif ecg["classification"] == "Potentially life-threatening arrhythmia":
    st.error(ecg["classification"])
else:
    st.warning(ecg["classification"])

# Overview metrics
col1, col2 = st.columns(2)

with col1:
    st.metric("Heart Rate", ecg["heart_rate"])

with col2:
    st.metric("Rhythm", ecg["rhythm"])

st.divider()

# Main content columns
left_col, right_col = st.columns([1, 1])

with left_col:
    st.subheader("ECG Characteristics")

    st.write("**P Wave**")
    st.write(ecg["p_wave"])

    st.write("**QRS Complex**")
    st.write(ecg["qrs_complex"])

    st.write("**R-R Interval**")
    st.write(ecg["rr_interval"])

with right_col:
    st.subheader("Physiological Explanation")
    st.write(ecg["description"])

    st.subheader("Clinical Significance")
    st.write(ecg["clinical_significance"])

st.divider()

st.caption(
    "ECG Explorer is an educational application. "
    "It is not intended for clinical diagnosis."
)
