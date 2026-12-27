import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
#a) Create a DataFrame with categorical and numerical columns: Category, Values, Values2, and Scores.
data ={
    'Category' : ['A', 'B', 'C', 'D'],
    'Values' : [12, 78, 32, 98],
    'Values2' : [69, 92,57,40],
    'Scores' : [73,92,85,23]
}
df = pd.DataFrame(data)
#b) Plot a line chart showing the mean of 'Values' grouped by 'Category'.
plt.figure(figsize=(10,5))
plt.plot(df['Category'],df['Values'])
plt.ylabel('Values')
plt.xlabel('Category')
plt.show()
#c) Create a bar plot showing the average 'Values2' for each 'Category'.
plt.figure(figsize=(10,5))
plt.bar(df['Category'],df['Values2'])
plt.ylabel('Values2')
plt.xlabel('Category')
plt.show()
#d) Generate a scatter plot between 'Values' and 'Values2'.

#e) Plot a histogram to visualize the distribution of 'Scores'.
plt.figure(figsize = (10,4))
sns.histplot(df['Scores'], kde = False, color = 'lightblue')
plt.title('Histogram of Random Values using seaborn')
plt.xlabel('Values')
plt.ylabel('Count')
plt.show()
#f) Create a box plot for the 'Scores' column to show distribution and outliers.
#g) Display a heatmap of the correlation matrix for 'Values', 'Values2', and 'Scores'.
#h) Plot a pie chart showing the percentage distribution of the 'Category' column.