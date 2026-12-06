"""Shared colours and plotly layout for the MECENCLI course figures."""
import plotly.graph_objects as go

NAVY = "#170f38"
TEAL = "#3a46f5"
PINK = "#da3bf7"
GREEN = "#43B02A"
LGREEN = "#3e8066"
RED = "#CE0037"
ORANGE = "#FE5000"
GREY = "#888B8D"


def style(fig, width=560, height=400, xtitle=None, ytitle=None, legend=None):
    """Apply the template look (transparent background, light grid, navy text)."""
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        width=None,          # responsive: the figure takes the width of its column
        autosize=True,
        height=height,
        font=dict(color=NAVY, size=14),
        margin=dict(l=60, r=20, t=60, b=55),
        legend=legend if legend is not None else dict(orientation="h", x=0, y=1.02, yanchor="bottom", bgcolor="rgba(255,255,255,0.6)"),
    )
    fig.update_xaxes(title=xtitle, showgrid=True, gridcolor="lightgray", zeroline=False)
    fig.update_yaxes(title=ytitle, showgrid=True, gridcolor="lightgray", zeroline=False)
    return fig


def loglog(fig, x=True, y=True):
    """Clean decade ticks on log axes."""
    if x:
        fig.update_xaxes(type="log", dtick=1, exponentformat="power")
    if y:
        fig.update_yaxes(type="log", dtick=1, exponentformat="power")
    return fig


def add_slider(fig, labels, traces_per_step, always_visible=0, prefix="", active=0, y=-0.18):
    """Turn groups of traces into slider steps.

    The first `always_visible` traces stay visible on every step; then each step
    shows its own group of `traces_per_step` traces.
    """
    n_total = len(fig.data)
    steps = []
    for k, lab in enumerate(labels):
        vis = [True] * always_visible + [False] * (n_total - always_visible)
        for j in range(traces_per_step):
            vis[always_visible + k * traces_per_step + j] = True
        steps.append(dict(method="update", args=[{"visible": vis}], label=str(lab)))
    for i, tr in enumerate(fig.data):
        tr.visible = steps[active]["args"][0]["visible"][i]
    fig.update_layout(
        sliders=[dict(active=active, steps=steps, currentvalue=dict(prefix=prefix, font=dict(color=NAVY)),
                      pad=dict(t=45), y=y, len=0.86, x=0.07)]
    )
    return fig
