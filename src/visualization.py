
import plotly.graph_objects as go


def plot_ecg(time, signal, lead_name):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=time,
            y=signal,
            mode="lines",
            name=lead_name,
            line=dict(
                color="#D62828",
                width=1.5
            )
        )
    )

    fig.update_layout(
        title="ECG Recording",
        xaxis_title="Time (s)",
        yaxis_title="Amplitude (mV)",
        template="plotly_white",
        hovermode="x unified",
        height=450
    )

    fig.update_xaxes(showgrid=True)
    fig.update_yaxes(showgrid=True)

    return fig
