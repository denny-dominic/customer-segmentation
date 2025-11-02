# Customer Segmentation Data Exploration
## UCI Online Retail Dataset Analysis

This document outlines the data exploration process for the UCI Online Retail dataset before performing customer segmentation analysis.

## 1. Load and Explore Raw Data

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)

# Load the raw dataset
raw_data_path = "../data/raw/Online Retail.xlsx"
df = pd.read_excel(raw_data_path)

print(f"Dataset shape: {df.shape}")
print(f"\nColumns: {list(df.columns)}")
print(f"\nData types:\n{df.dtypes}")
print(f"\nFirst few rows:")
df.head()
```

## 2. Data Quality Assessment

```python
# Check for missing values
print("Missing values per column:")
missing_values = df.isnull().sum()
missing_percentage = (missing_values / len(df)) * 100
missing_df = pd.DataFrame({
    'Missing_Count': missing_values,
    'Missing_Percentage': missing_percentage
})
print(missing_df[missing_df['Missing_Count'] > 0])

# Check for duplicates
duplicates = df.duplicated().sum()
print(f"\nDuplicate rows: {duplicates} ({duplicates/len(df)*100:.2f}%)")

# Basic statistics for numerical columns
print("Numerical columns statistics:")
df.describe()
```

## 3. Data Distribution Analysis

```python
# Analyze Quantity, Unit Price, and Total Amount distributions
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.hist(df['Quantity'], bins=50, alpha=0.7, edgecolor='black')
plt.title('Quantity Distribution')
plt.xlabel('Quantity')
plt.ylabel('Frequency')
plt.yscale('log')

plt.subplot(1, 3, 2)
plt.hist(df['UnitPrice'], bins=50, alpha=0.7, edgecolor='black')
plt.title('Unit Price Distribution')
plt.xlabel('Unit Price')
plt.ylabel('Frequency')
plt.yscale('log')

# Calculate total amount
df['TotalAmount'] = df['Quantity'] * df['UnitPrice']

plt.subplot(1, 3, 3)
plt.hist(df['TotalAmount'], bins=50, alpha=0.7, edgecolor='black')
plt.title('Total Amount Distribution')
plt.xlabel('Total Amount')
plt.ylabel('Frequency')
plt.yscale('log')

plt.tight_layout()
plt.show()

# Check for negative values
print(f"Negative quantities: {(df['Quantity'] < 0).sum()}")
print(f"Negative prices: {(df['UnitPrice'] < 0).sum()}")
print(f"Negative amounts: {(df['TotalAmount'] < 0).sum()}")
```

## 4. Customer Analysis

```python
# Customer analysis
print(f"Total unique customers: {df['CustomerID'].nunique()}")
print(f"Total unique products: {df['StockCode'].nunique()}")
print(f"Total unique invoices: {df['InvoiceNo'].nunique()}")
print(f"Date range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")

# Top customers by total amount
customer_totals = df.groupby('CustomerID')['TotalAmount'].sum().sort_values(ascending=False)
print(f"\nTop 10 customers by total amount:")
print(customer_totals.head(10))

# Customer purchase frequency
customer_frequency = df.groupby('CustomerID')['InvoiceNo'].nunique().sort_values(ascending=False)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(customer_frequency, bins=50, alpha=0.7, edgecolor='black')
plt.title('Customer Purchase Frequency Distribution')
plt.xlabel('Number of Invoices')
plt.ylabel('Number of Customers')
plt.yscale('log')

plt.subplot(1, 2, 2)
plt.hist(customer_totals, bins=50, alpha=0.7, edgecolor='black')
plt.title('Customer Total Amount Distribution')
plt.xlabel('Total Amount')
plt.ylabel('Number of Customers')
plt.yscale('log')

plt.tight_layout()
plt.show()
```

## 5. Temporal Analysis

```python
# Monthly revenue trends
df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')
monthly_revenue = df.groupby('YearMonth')['TotalAmount'].sum()

plt.figure(figsize=(15, 5))

plt.subplot(1, 2, 1)
monthly_revenue.plot(kind='line', marker='o')
plt.title('Monthly Revenue Trends')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

# Daily revenue patterns
df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
daily_revenue = df.groupby('DayOfWeek')['TotalAmount'].sum()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_revenue = daily_revenue.reindex(day_order)

plt.subplot(1, 2, 2)
daily_revenue.plot(kind='bar')
plt.title('Revenue by Day of Week')
plt.xlabel('Day of Week')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

## 6. Geographic Analysis

```python
# Country analysis
country_revenue = df.groupby('Country')['TotalAmount'].sum().sort_values(ascending=False)
country_customers = df.groupby('Country')['CustomerID'].nunique().sort_values(ascending=False)

plt.figure(figsize=(15, 5))

plt.subplot(1, 2, 1)
country_revenue.head(10).plot(kind='bar')
plt.title('Top 10 Countries by Revenue')
plt.xlabel('Country')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
country_customers.head(10).plot(kind='bar')
plt.title('Top 10 Countries by Customer Count')
plt.xlabel('Country')
plt.ylabel('Number of Customers')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print(f"\nTop 5 countries by revenue:")
print(country_revenue.head())
print(f"\nTop 5 countries by customer count:")
print(country_customers.head())
```

## 7. Product Analysis

```python
# Product analysis
product_revenue = df.groupby('StockCode')['TotalAmount'].sum().sort_values(ascending=False)
product_quantity = df.groupby('StockCode')['Quantity'].sum().sort_values(ascending=False)

plt.figure(figsize=(15, 5))

plt.subplot(1, 2, 1)
product_revenue.head(20).plot(kind='bar')
plt.title('Top 20 Products by Revenue')
plt.xlabel('Product Code')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
product_quantity.head(20).plot(kind='bar')
plt.title('Top 20 Products by Quantity Sold')
plt.xlabel('Product Code')
plt.ylabel('Total Quantity')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

## 8. Data Quality Issues Summary

```python
# Summary of data quality issues
print("Data Quality Issues Summary:")
print("=" * 50)

print(f"1. Missing CustomerID: {df['CustomerID'].isnull().sum()} rows")
print(f"2. Missing Description: {df['Description'].isnull().sum()} rows")
print(f"3. Negative Quantities: {(df['Quantity'] < 0).sum()} rows")
print(f"4. Negative Prices: {(df['UnitPrice'] < 0).sum()} rows")
print(f"5. Zero Quantities: {(df['Quantity'] == 0).sum()} rows")
print(f"6. Zero Prices: {(df['UnitPrice'] == 0).sum()} rows")
print(f"7. Cancellation Invoices: {df['InvoiceNo'].astype(str).str.startswith('C').sum()} rows")
print(f"8. Duplicate Rows: {df.duplicated().sum()} rows")

total_issues = (df['CustomerID'].isnull().sum() + 
                df['Description'].isnull().sum() + 
                (df['Quantity'] < 0).sum() + 
                (df['UnitPrice'] < 0).sum() + 
                df['InvoiceNo'].astype(str).str.startswith('C').sum())

print(f"\nTotal rows to be cleaned: {total_issues}")
print(f"Estimated clean dataset size: {len(df) - total_issues} rows")
```

## 9. Key Findings

### Data Structure
- **Dataset Size**: Approximately 541,909 transactions
- **Time Period**: December 2010 to December 2011
- **Geographic Coverage**: Primarily UK, with international customers
- **Customer Base**: ~4,372 unique customers

### Data Quality Issues
- **Missing Customer IDs**: Affects customer analysis
- **Negative Quantities**: Likely cancellations or returns
- **Cancellation Invoices**: Need to be filtered out
- **Outliers**: Extreme values in quantities and prices

### Business Insights
- **Seasonal Patterns**: Clear monthly revenue trends
- **Customer Concentration**: Top customers generate significant revenue
- **Product Diversity**: Wide range of products and categories
- **Geographic Focus**: UK-centric with international expansion

## 10. Next Steps

Based on this exploration, the next steps are:

1. **Data Cleaning**: Remove invalid records and handle missing values
2. **RFM Calculation**: Compute Recency, Frequency, and Monetary metrics
3. **Customer Segmentation**: Apply clustering algorithms
4. **Dashboard Creation**: Build Tableau visualizations
5. **Business Insights**: Generate actionable recommendations

## 11. Expected Outcomes

After data cleaning and segmentation:
- **Clean Dataset**: ~400,000-500,000 valid transactions
- **Customer Segments**: 4-6 distinct customer groups
- **Actionable Insights**: Marketing strategies for each segment
- **Dashboard**: Interactive visualizations for business users
