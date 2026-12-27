import pandas as pd
df = pd.read_csv("C:/Users/admin/Desktop/2-1/DAV/temperature.csv")
#a) Inspect the first few rows
print(df.head())
#b) Parse 'date' column to datetime type
df['date'] = pd.to_datetime(df['date'])
#c) Handle missing temperature values (e.g., fill with mean)
df['temperature_celsius'] = df['temperature_celsius'].fillna(df['temperature_celsius'].mean())
#d) Add a column for temperature in Fahrenheit
df['temperature_fahrenheit'] = df['temperature_celsius'] * 9 / 5 + 32
#e) Add a 7-day rolling average temperature (Celsius)
df['temp_7day_avg'] = df['temperature_celsius'].rolling(window = 7).mean()
#f) Normalize temperature (Min-Max scaling)
temp_min = df['temperature_celsius'].min()
temp_max = df['temperature_celsius'].max()
df['temperature_normalized'] = (df['temperature_celsius'] - temp_min) / (temp_max - temp_min)
print(df)
#g) Save the transformed data to a new CSV file
df.to_csv("C:/Users/admin/Desktop/2-1/DAV/temperature_new.csv", index=False)
