import plotly.express as px
import pandas as pd

data = pd.read_csv('b.csv')

fig = px.choropleth(
    data,
    locations='country',
    locationmode='country names',
    color='gdp',
    hover_name='population',
    projection='natural earth',
    title='GDP by Country'
)

fig.show()
