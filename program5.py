import pandas as pd
data={'Salary':[40000, 42000, 43000, 44000, 45000, 100000]}
df=pd.DataFrame(data)

Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3-Q1

lower_b = Q1 - 1.5*IQR
upper_b = Q3 + 1.5*IQR

print(f"LowerB {lower_b} UpperB {upper_b}")

outliers = df[(df['Salary'] < lower_b) | (df['Salary'] > upper_b)]
print(f"\nOutlier detected: {outliers}")
#define a func to cap outlier
def cap_value(x):
    if x<lower_b:
        return lower_b
    elif x>upper_b:
        return upper_b
    else:
        return x

#apply func
df['Salary']=df['Salary'].apply(cap_value)
print("Data after capping outliers: ")
print(df)
print("Data is smoooooooothed")
