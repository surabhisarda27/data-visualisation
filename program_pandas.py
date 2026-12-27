import pandas as pd
df = pd.read_csv("C:/Users/admin/Desktop/2-1/DAV/employee_salary_dataset.csv")
#print(df.head(10))
#print(df['salary'].dtype)
#print(df.dtypes)
#print(df.columns)
#print(df.describe())
#print(df.max())
#df_rank = df.groupby(['rank']).mean(numeric_only=True)
#print(df_rank)
#df_r = df.groupby(['rank'], sort=False)['salary'].mean()
#print(df_r)
df_f = df[df['gender'] == 'Female']
print(df_f)
#df_s = df[df['salary'] > 120000]
#print(df_s)