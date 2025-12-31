import plotly.graph_objects as go

x = [1, 2, 3]
y = [4, 5, 6]
z = [7, 8, 9]

fig = go.Figure(
    data=[go.Scatter3d(x=x, y=y, z=z)],
    layout=go.Layout(
        scene=dict(
            xaxis=dict(backgroundcolor="red"),
            yaxis=dict(backgroundcolor="green"),
            zaxis=dict(backgroundcolor="pink")
        )
    )
)

fig.show()
