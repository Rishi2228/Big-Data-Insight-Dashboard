import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\LENOVO\OneDrive\Desktop\CODEX RPOJECTS\Walmart_sales.csv")
df.head()
df.info()
df.describe()
df.isnull().sum()

#covert date column
df['Date']=pd.to_datetime(df['Date'],dayfirst=True)

#calculate KPIs
total_sales=df['Weekly_Sales'].sum()
average_sales=df['Weekly_Sales'].mean()
highest_sales=df['Weekly_Sales'].max()
minimum_sales=df['Weekly_Sales'].min()
total_stores=df['Store'].nunique()

#weekly sales trend 
plt.figure(figsize=(12,5))
plt.plot(df['Date'],df['Weekly_Sales'])
plt.title('Weekly Sales Trend')
plt.xlabel('Date')
plt.ylabel('Weekly_Sales')
plt.xticks(rotation=45)

plt.show()

#store-wise sales
store_sales = df.groupby("Store")["Weekly_Sales"].sum()

plt.figure(figsize=(12,5))

plt.bar(store_sales.index, store_sales.values)

plt.title("Store-wise Sales")
plt.xlabel("Store")
plt.ylabel("Sales")

plt.show()

#Holiday vs Non-Holiday Sales
holiday_sales = df.groupby("Holiday_Flag")["Weekly_Sales"].sum()

plt.figure(figsize=(6,6))

plt.pie(
    holiday_sales,
    labels=["Non-Holiday","Holiday"],
    autopct="%1.1f%%"
)

plt.title("Holiday Sales Comparison")

plt.show()

#Temperature vs Sales
plt.figure(figsize=(8,5))

plt.scatter(df["Temperature"], df["Weekly_Sales"])

plt.xlabel("Temperature")
plt.ylabel("Weekly Sales")

plt.title("Temperature vs Sales")

plt.show()

#Unemployment vs Sales
plt.figure(figsize=(8,5))

plt.scatter(df["Unemployment"], df["Weekly_Sales"])

plt.xlabel("Unemployment")
plt.ylabel("Weekly Sales")

plt.title("Unemployment vs Sales")

plt.show()

#CPI vs Sales
plt.figure(figsize=(8,5))

plt.scatter(df["CPI"], df["Weekly_Sales"])

plt.xlabel("CPI")
plt.ylabel("Weekly Sales")

plt.title("CPI vs Sales")

plt.show()

df.to_csv('Walmart_Sale_Final',index=False)