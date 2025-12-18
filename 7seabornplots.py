import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset('tips')
print(df.head())

# Apply style BEFORE plotting
sns.set_style('whitegrid', rc={
                "lines.linewidth": 2.5,
                "grid.color": "red",
                "xtick.color": "blue"
})

# Scatter plot
sns.scatterplot(x=df['total_bill'], y=df['tip'], hue=df['sex'])


