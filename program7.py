import pandas as pd
from sklearn.preprocessing import MinMaxScaler, LabelEncoder
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", None],
    "Age": [25, 30, None, 40, 22, 28],
    "Salary": [40000, 42000, 43000, 1000000, 45000, 47000],
    "Department": ["HR", "IT", "Finance", "IT", None, "HR"]
}
df = pd.DataFrame(data)
#a) Explore the dataset to understand its structure, data types, and summary statistics using functions like head(), info(), and describe()?
print(df.head())
print(df.info())
print(df.describe())
#b) How would you handle missing values in the dataset?
df['Name'] = df['Name'].fillna(df['Name'].mode()[0])
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Department'] = df['Department'].fillna(df['Department'].mode()[0])
print("after handling missing values")
print(df)
#c) How can you detect and treat outliers in the Salary column using the Interquartile Range (IQR) method, and then smooth them by capping values outside the lower and upper bounds?
Q1  = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3 - Q1
lower_b = Q1 - 1.5 * IQR
upper_b = Q3 + 1.5 * IQR
outlier = df[(df['Salary'] < lower_b) | (df['Salary'] > upper_b)]
print(outlier)
def cap_value(x):
    if x<lower_b:
        return lower_b
    elif x>upper_b:
        return upper_b
    else:
        return x
df['Salary']=df['Salary'].apply(cap_value)
print("Data after capping outliers: ")
print(df)
#d) How would you normalize or scale the numerical features (Age and Salary) so that their values fall within the same range (e.g., between 0 and 1) using MinMaxScaler?
scaler = MinMaxScaler()
df['Age_normalised'] = scaler.fit_transform(df[['Age']])
df['Salary_normalised'] = scaler.fit_transform(df[['Salary']])
print("After normalizing salaries and age: ")
print(df)
#e) How can you encode categorical data, such as the Department column, into numerical values using LabelEncoder so that the dataset is ready for machine learning models?
le = LabelEncoder()
df['Department_encoded'] = le.fit_transform(df['Department'])
print("After encoding department: ")
print(df)