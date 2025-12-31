import numpy as np
from bokeh.layouts import gridplot
from bokeh.plotting import figure, show

# 1. Generate Data
x = np.linspace(0, 4*np.pi, 100)
y = np.sin(x)

# 2. Define Tools
TOOLS = "pan,wheel_zoom,box_zoom,reset,save,box_select"

# 3. Create Figure 1 (Example 1)
p1 = figure(title="Example 1", tools=TOOLS)

# Add circle renderers with legends
p1.circle(x, y, legend_label="sin(x)")
p1.circle(x, 2*y, legend_label="2*sin(x)", color="orange")
p1.circle(x, 3*y, legend_label="3*sin(x)", color="green")

# Set legend title
p1.legend.title = 'Markers'

# 4. Create Figure 2 (Example 2)
p2 = figure(title="Example 2", tools=TOOLS)

# Add various renderers (circle, line, square)
p2.circle(x, y, legend_label="sin(x)")
p2.line(x, y, legend_label="sin(x)")

p2.line(x, 2*y, legend_label="2*sin(x)",
        line_dash=(4, 4), line_color="orange", line_width=2)

p2.square(x, 3*y, legend_label="3*sin(x)", fill_color=None, line_color="green")
p2.line(x, 3*y, legend_label="3*sin(x)", line_color="green")

# Set legend title
p2.legend.title = 'Lines'

# 5. Display the plots in a grid layout
# Note: gridplot takes a list of plots. ncols=2 arranges them in 2 columns.
show(gridplot([p1, p2], ncols=2, width=400, height=400))