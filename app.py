import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="ECG Explorer",
    page_icon="❤️",
    layout="wide"
)

st.title("ECG Explorer")
st.write("An interactive platform for learning ECG patterns.")

# Educational demonstration data
fs = 250
t = np.arange(0, 5, 1 / fs)

def gaussian(x, center, width, amplitude):
    return amplitude * np.exp(
        -0.5 * ((x - center) / width) ** 2
    )

def generate_demo_ecg(t):
    signal = np.zeros_like(t)

    for beat in np.arange(0.5, 5, 1.0):
        signal += gaussian(t, beat - 0.20, 0.04, 0.12)
        signal += gaussian(t, beat - 0.025, 0.01, -0.15)
        signal += gaussian(t, beat, 0.012, 1.0)
        signal += gaussian(t, beat + 0.03, 0.012, -0.25)
        signal += gaussian(t, beat + 0.25, 0.08, 0.30)

    return signal

ecg = generate_demo_ecg(t)

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=t,
    y=ecg,
    mode="lines",
    name="Illustrative ECG"
))

fig.update_layout(
    title="Normal Sinus Rhythm — Schematic Example",
    xaxis_title="Time (s)",
    yaxis_title="Relative amplitude (a.u.)",
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("ECG Characteristics")

st.write("""
- P wave: Represents atrial depolarization.
- QRS complex: Represents ventricular depolarization.
- T wave: Represents ventricular repolarization.
- R–R interval: Time between consecutive R peaks.
""")

st.info(
    "This is a synthetic educational waveform, "
    "not a real patient ECG or diagnostic output."
)
