<div align="cemter">

# 📊 Swiggy Sales Analysis System

A desktop-based **Swiggy Sales Analysis System** built with **Python and Tkinter**. The application provides an interactive GUI for loading Swiggy sales datasets and analyzing sales performance using charts, KPIs, and summary tables.

The system supports both **Excel (`.xlsx`, `.xls`)** and **CSV (`.csv`)** datasets.

</div>

---

## 🚀 Features

- 🖥️ User-friendly Tkinter GUI
- 📂 Load Excel or CSV datasets
- 💰 Total Sales calculation
- ⭐ Average Rating analysis
- 🛒 Average Order Value
- 📈 Total Rating Count
- 📦 Total Orders
- 📅 Monthly sales analysis
- 🗓️ Daily sales analysis
- 🥗 Veg vs Non-Veg sales analysis
- 🗺️ Sales by State
- 🏙️ Top 5 Cities by Sales
- 📊 Quarterly sales summary
- 📋 Dataset preview
- 🔄 Refresh analysis
- 📉 Matplotlib charts

---

## 🖼️ Dashboard Sections

| Section | Description |
|---|---|
| **Overview** | Overall Swiggy sales performance |
| **Monthly Sales** | Monthly revenue trend |
| **Daily Sales** | Sales by day of the week |
| **Veg vs Non-Veg** | Revenue comparison |
| **Sales by State** | Revenue by state |
| **Top Cities** | Top 5 cities by sales |
| **Quarterly Summary** | Quarterly sales, ratings and orders |
| **Data Preview** | Preview of the loaded dataset |

---

## 🛠️ Technologies Used

- **Python**
- **Tkinter** – GUI development
- **Pandas** – Data processing
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **OpenPyXL** – Excel file support

---

## 📂 Dataset Requirements

The dataset should contain these columns:

```text
Price (INR)
Rating
Rating Count
Order Date
Dish Name
State
City
```

### Example

| Price (INR) | Rating | Rating Count | Order Date | Dish Name | State | City |
|---:|---:|---:|---|---|---|---|
| 250 | 4.5 | 120 | 2024-01-15 | Chicken Biryani | West Bengal | Kolkata |
| 180 | 4.2 | 85 | 2024-01-16 | Paneer Tikka | Maharashtra | Mumbai |
| 320 | 4.7 | 210 | 2024-01-18 | Mutton Biryani | Delhi | Delhi |

---

## 📊 Analysis Performed

### 💰 Sales KPIs

The dashboard calculates:

- **Total Sales**
- **Average Rating**
- **Average Order Value**
- **Total Rating Count**
- **Total Orders**

### 📅 Monthly Analysis

Sales are grouped by month to show the revenue trend.

### 🗓️ Daily Analysis

Sales are analyzed for:

```text
Monday
Tuesday
Wednesday
Thursday
Friday
Saturday
Sunday
```

### 🥗 Veg vs Non-Veg

The application automatically identifies non-vegetarian dishes using keywords such as:

```text
chicken
egg
fish
mutton
prawn
biryani
kabab
kebab
non-veg
non veg
```

### 🗺️ State Analysis

Revenue is grouped by state and displayed using a horizontal bar chart.

### 🏙️ Top Cities

The application identifies the **Top 5 Cities by Sales**.

### 📊 Quarterly Analysis

The quarterly summary contains:

- Total Sales
- Average Rating
- Total Orders

---

## 🧹 Data Processing

When a dataset is loaded, the application:

1. Reads the Excel or CSV file.
2. Cleans column names.
3. Checks required columns.
4. Converts numeric fields.
5. Converts `Order Date` into date format.
6. Removes rows without usable `Price (INR)` values.
7. Creates monthly, daily, food-category and quarterly fields.

---
## ⚠️ Important Notes

- The dataset must contain all required columns.
- `Price (INR)` should contain valid numeric values.
- `Order Date` should contain valid date values.
- The application automatically detects several non-vegetarian keywords.
- Large datasets may take longer to process.

---
<p align="center">
  <b>Zabir Hasan</b>
  <br />
  Python Developer | Machine Learning Enthusiast
  <br />
  🌐 <a href="https://www.zabirhasan.com">www.zabirhasan.com</a>
</p>



