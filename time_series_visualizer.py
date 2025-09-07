import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data
df = df = pd.read_csv('fcc-forum-pageviews.csv')

# Clean data
# Transforms the values in the 'date' column in the correct format 'datetime'
df['date'] = pd.to_datetime(df['date'])
# .set_index replaces the default row numbers with the values from the column 'date'
df = df.set_index('date')
# Removing outliers (did something similar in the last exercise)
df = df[(df['value'] >= df['value'].quantile(0.025)) & 
(df['value'] <= df['value'].quantile(0.975))]

# Line Plot
# It shows the overall trend of daily page views over time
def draw_line_plot():
    # Create a figure and axis (just like last exercise)
    fig, ax = plt.subplots(figsize=(14, 7))

    # Plot line of page views over time
    ax.plot(df.index, df['value'], color='r', linewidth=1)
    
    # Add title and axis labels
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date') # label for x
    ax.set_ylabel('Page Views') # label for y

    # Save image and return fig 
    fig.savefig('line_plot.png')
    return fig

# Bar Plot
# It shows the average monthly page views grouped by year

def draw_bar_plot():
    # Copy dataframe
    df_bar = df.copy()

    # Create new columns to group the data by year and by month for the bar plot
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name() # extracts the full month name from the datetime format

    # Group data by year and month, then calculate monthly averages
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack() #the unstack makes each month becomes a column and the years become rows

    # Create bar plot
    fig = df_bar.plot(kind='bar', figsize=(14, 7)).figure
    
    # Add labels and legend
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(
        title='Months',
        labels=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    )

    # Save image and return fig 
    fig.savefig('bar_plot.png')
    return fig

# Box Plots
# It shows the data distribution and outliers
# - First box plot: yearly distribution (trend over years)
# - Second box plot: monthly distribution (seasonality across years)

def draw_box_plot():
    # Prepare data for box plots
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Create side-by-side plots
    fig, axes = plt.subplots(1, 2, figsize=(20, 8))

    # Year-wise box plot (trend)
    # x='year': Each year gets its own box.
    # y='value': The box represents page view counts for that year.
    # data=df_box: Uses the dataframe with "year" and "value" columns.
    # ax=axes[0]: Draws it in the first subplot (the one on the left).
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0]).set(title='Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Month-wise box plot (seasonality)
    # ax=axes[0]: Draws it in the second subplot (the one on the right).
    # order is the sequence wanted for the months
    sns.boxplot(
        x='month', y='value', data=df_box,
        order=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        ax=axes[1]
    ).set(title='Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')



    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
