import pandas as pd
csv_file = 'C:/Users/admin/Desktop/DAV/files/iris.csv'
df_csv = pd.read_csv(csv_file)
print("CSV file head data:")
print(df_csv.head())
print("CSV file tail data:")
print(df_csv.tail())
excel_file = 'C:/Users/admin/Desktop/DAV/files/iris (2).xlsx'
df_excel = pd.read_excel(excel_file)
print("Excel file head data:")
print(df_excel.head())
print("Excel file tail data:")
print(df_excel.tail())
txt_file = 'C:/Users/admin/Desktop/DAV/files/iris.txt'
df_txt = pd.read_csv(txt_file, sep='\t') #\t used for spacing
print("Text file head data:")
print(df_txt.head())
print("Text file tail data:")
print(df_txt.tail())