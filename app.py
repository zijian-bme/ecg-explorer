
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

st.title("ECG Explorer")
st.write(
    "Explore different ECG rhythms and learn "
    "their distinguishing characteristics."
)

library = load_ecg_library()
ecg_names = get_ecg_names(library)

selected_key = st.selectbox(
    "Select an ECG rhythm:",
    options=list(ecg_names.keys()),
    format_func=lambda key: ecg_names[key]
)

selected_ecg = library[selected_key]

st.header(selected_ecg["name"])

st.subheader("Classification")
st.write(selected_ecg["classification"])

st.subheader("ECG Characteristics")

st.table({
    "Characteristic": [
        "Heart Rate",
        "Rhythm",
        "P Wave",
        "QRS Complex",
        "R-R Interval"
    ],
    "Description": [
        selected_ecg["heart_rate"],
        selected_ecg["rhythm"],
        selected_ecg["p_wave"],
        selected_ecg["qrs_complex"],
        selected_ecg["rr_interval"]
    ]
})

st.subheader("Physiological Explanation")
st.write(selected_ecg["description"])

st.subheader("Clinical Significance")
st.write(selected_ecg["clinical_significance"])

st.caption(
    "Educational content only. "
    "Not intended for clinical diagnosis."
)
