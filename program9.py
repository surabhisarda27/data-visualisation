import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
#a) Create a DataFrame with daily sales data for 20 days, indexed by date.
data = {
    'date' : pd.date_range(start='2023-01-10', periods=20, freq='D'),
    'sales': [100, 120, 130, 115, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300]
}
df = pd.DataFrame(data)
df.set_index('date', inplace=True)
#b) Plot the original daily sales time series.
plt.figure(figsize=(10,4))
plt.plot(df['sales'], label='sales')
plt.title('Daily basis Time series')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.legend()
plt.show()
#c) Fit an ARIMA model with order (1, 1, 1) on the sales data.
model = ARIMA(df['sales'], order=(1,1,1))
#d) Forecast sales for the next 5 days using the fitted model.
model_fit = model.fit()
forecast = model_fit.forecast(steps=5)
#e) Display the forecasted sales values.
print("Forecast for next 5 days ")
print(forecast)
#f) Plot both the historical sales and the forecasted sales on the same graph.
plt.figure(figsize=(10,4))
plt.plot(df['sales'], label='historical sales')
plt.plot(forecast.index, forecast, label='forecast', marker='o')
plt.title('Daily basis Time series with forecasted data')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.show()