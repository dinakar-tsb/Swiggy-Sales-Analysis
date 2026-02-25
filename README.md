# Swiggy Sales Analysis 

##  Project Overview

This project performs Exploratory Data Analysis (EDA) on Swiggy food delivery data to understand sales performance, customer behavior, and revenue trends.

The analysis focuses on identifying patterns across time, food category, cities, and states using Python data analysis and visualization libraries.

---

##  Tools & Libraries Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly

---

##  Dataset

* Source: Swiggy sales dataset (Excel file)
* File used: `swiggy_data.xlsx`

---

##  Key Performance Indicators (KPIs)

* Total Sales
* Average Rating
* Average Order Value (AOV)
* Total Orders
* Ratings Count

---

##  Analysis Performed

###  Monthly Sales Trend

* Converted order date into datetime format
* Grouped revenue by month
* Visualized using line chart

###  Daily Revenue Trend

* Extracted weekday names
* Ordered days from Monday → Sunday
* Created bar chart with revenue labels

###  Veg vs Non-Veg Revenue

* Created food category using keyword-based classification
* Compared revenue contribution using donut chart

###  Revenue by State

* Aggregated total sales by state
* Horizontal bar chart for comparison

###  Quarterly Performance Summary

* Created quarter column
* Calculated:

  * Total Sales
  * Average Rating
  * Total Orders

###  Top 5 Cities by Sales

* Identified highest performing cities
* Horizontal ranking chart

###  Weekly Revenue Trend

* Grouped data weekly
* Visualized revenue fluctuations over time

---

##  How to Run the Project

1. Install required libraries:

```
pip install -r requirements.txt
```

2. Open the notebook or Python script.
3. Run all cells.

---

##  Project Outcome

This analysis helps understand:

* Sales growth patterns
* Customer rating trends
* Regional performance
* Food preference (Veg vs Non-Veg)
* Weekly
