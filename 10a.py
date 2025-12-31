import pandas as pd
import plotly.express as px

# Read the local CSV file
dollar_conv = pd.read_csv('a.csv')

# Uses px.line because we are drawing a line graph of the Rate over Date
fig = px.line(dollar_conv, x='DATE', y='RATE', title='Dollar vs Rupee')
fig.show()