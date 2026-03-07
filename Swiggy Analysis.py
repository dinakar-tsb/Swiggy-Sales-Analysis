# SWIGGY SALES ANALYSIS
# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Import Data
df = pd.read_excel("swiggy_data.xlsx")
print(df.head())
print(df.tail())

# Metadata
print("No of rows:", df.shape[0])
print("No of fields:", df.shape[1])
print(df.info())

# Data types
print(df.dtypes)
print(df.describe())

# KPI's
# Total Sales
total_sales = df["Price (INR)"].sum()
print("Total sales (INR):", round(total_sales,2))

# Average Rating
avg_rating = df["Rating"].mean()
print("Average Rating:",round(avg_rating,2))

# Average Order value
avg_order_value = df["Price (INR)"].mean()
print("Average Order Value :", round(avg_order_value,2))

# Ratings Count
ratings_count = df["Rating Count"].sum()
print("Ratings Count :", round(ratings_count,2))

# Total Orders
total_orders = len(df)
print("Total orders :",total_orders)

# CHARTS DESIGN/
# Monthly sales trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_revenue = df.groupby("YearMonth")["Price (INR)"].sum().reset_index()

plt.figure()

plt.plot(
    monthly_revenue["YearMonth"],
    monthly_revenue["Price (INR)"]
)

plt.xticks(rotation=45)
plt.xlabel("Month")
plt.ylabel("Total Sales (INR)")
plt.title("Monthly Sales Trend")
plt.tight_layout()
plt.show()

# Daily Sales Trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["DayName"] = df["Order Date"].dt.day_name()

daily_revenue = (
    df.groupby("DayName")["Price (INR)"].sum()
    .reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
    .reset_index()
)

daily_revenue.columns = ["Day", "Revenue (INR)"]
plt.figure(figsize=(10,5))
ax = sns.barplot(
    x="Day",
    y="Revenue (INR)",
    hue = "Day",
    data=daily_revenue,
    palette = "viridis",
    legend = False
)

for bar in ax.patches:
    value = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width()/2,
        value,
        f"{value/1_00_000:.1f}M",
        ha = "center",
        va = "bottom"
    )
    
plt.title("Daily Revenue Trend (Mon - Sun)")
plt.xlabel("Day")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation = 30)
plt.show()  

# Total Sales by Food Type (Veg vs Non Veg)
non_veg_keywords =[
    "chicken","egg","fish","mutton",
    "prawn","biriyani","kebab",
    "non veg"
]

df["Food Category"] = np.where(
    df["Dish Name"].str.lower().str.contains("|".join(non_veg_keywords),na = False),
    "Non Veg",
    "Veg"
)

food_revenue = (
    df.groupby ("Food Category")["Price (INR)"]
    .sum()
    .reset_index()
)

fig = px.pie(
    food_revenue,
    values = "Price (INR)",
    names = "Food Category",
    hole = 0.5,
    title = "Revenue Contribution : Veg vs Non veg"
)

fig.update_traces(
    textinfo = "percent+label",
    pull = [0.05,0]
)

fig.update_layout(
    height = 500,
    margin=dict(t=60, b=40, l=40, r=40)
)

fig.show()

# Total Sales by State
fig = px.bar(
    df.groupby("State")["Price (INR)"].sum()
      .reset_index()
      .sort_values("Price (INR)", ascending=False),

    x= "Price (INR)",
    y = "State",
    orientation = "h",
    title = "Revenue by state (INR)"
)

fig.update_layout(height = 600, yaxis = dict(autorange = "reversed"))
fig.show()

# Quarterly Performance Summary
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Quarter"] = df["Order Date"].dt.to_period("Q").astype(str)
quarterly_summary = (
    df.groupby("Quarter", as_index = False)
    .agg(
        Total_Sales = ("Price (INR)", "sum"),
        Avg_Rating = ("Rating", "mean"),
        Total_Orders = ("Order Date", "count")
    )
    .sort_values("Quarter")
)

print(quarterly_summary)

# Top 5 Cities by Sales
top_5_cities = (
    df.groupby("City")["Price (INR)"]
    .sum()
    .nlargest(5)
    .sort_values()
    .reset_index()
)

fig = px.bar(
   top_5_cities,
    x = "Price (INR)",
    y = "City",
    orientation = "h",
    title = "Top 5 Cities by Sales (INR)",
    color_discrete_sequence = ["red"]
)
fig.show()

# Weekly Trend Analysis
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Week"] = df["Order Date"].dt.to_period("W").astype(str)

weekly_revenue = (
    df.groupby("Week")["Price (INR)"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(12,5))
plt.plot(
    weekly_revenue["Week"],
    weekly_revenue["Price (INR)"],
    marker = "o"
)

plt.xticks(rotation = 45)
plt.title("Weekly Revenue Trend")
plt.xlabel("Week")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.show() 


