import pandas as pd
data = {
    'Name': ['John', 'Amy', 'Jake', 'Travis', 'LJ'],
    'Age': [20, 26, 20, 25, 23],
    'City': ['SF', 'New York', 'Chicago', 'Paris', 'Florida'],
    'Occupation': ['Engineer', 'Cop', 'Actor', 'Chef', 'Farmer']
}
df = pd.DataFrame(data)
print(df)
df.to_csv('C:/Users/admin/Desktop/DAV/data.csv', index=True)
