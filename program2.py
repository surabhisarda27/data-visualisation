import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
data = np.random.randn(100)
df = pd.DataFrame(data, columns = ['Values'])
print("summary statistics:")
print(df.describe())
plt.figure(figsize = (10,4))
plt.plot(df['Values'], label='Random Values', color = '#BA38FF')
plt.title('Random Values Line plot using matplotlib')
plt.xlabel('Index')
plt.ylabel('Values')
plt.legend()
plt.grid(False)
plt.show()

plt.figure(figsize = (10,4))
sns.histplot(df['Values'], kde = False, color = 'lightblue')
plt.title('Histogram of Random Values using seaborn')
plt.xlabel('Values')
plt.ylabel('Count')
plt.show()