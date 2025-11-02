# Customer Segmentation Dashboard

## Project Overview

This project analyzes customer behavior using the UCI Online Retail dataset to create actionable customer segments for business strategy. The analysis uses RFM (Recency, Frequency, Monetary) methodology combined with K-means clustering to identify distinct customer groups.

## Problem Statement

Retail businesses need to understand their customer base to:
- Target marketing campaigns effectively
- Optimize customer retention strategies
- Identify high-value customers
- Develop personalized customer experiences
- Increase customer lifetime value

## Methodology

### RFM Analysis
- **Recency**: How recently a customer made a purchase
- **Frequency**: How often a customer makes purchases
- **Monetary**: How much money a customer spends

### Clustering Approach
- **K-means clustering** with optimal k selection using silhouette score
- **Standardization** of RFM metrics for fair comparison
- **Business interpretation** of clusters for actionable insights

## Dataset

**UCI Online Retail Dataset**
- **Source**: [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/Online+Retail)
- **Content**: UK-based online retail transactions (2010-2011)
- **Features**: Invoice number, Stock code, Description, Quantity, Unit price, Customer ID, Country, Invoice date

## Project Structure

```
customer-segmentation-uk/
├── data/
│   ├── raw/                    # Original dataset
│   └── processed/              # Cleaned and analyzed data
├── scripts/
│   ├── data_preprocessing.py   # Data cleaning script
│   └── segmentation.py         # RFM analysis and clustering
├── notebooks/                  # Jupyter notebooks for exploration
├── tableau/                    # Tableau dashboard files
├── reports/                    # Analysis reports and insights
├── visuals/                    # Generated charts and graphs
└── README.md                   # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- Tableau Desktop (for dashboard viewing)

### Python Environment Setup
1. **Clone or download** this repository
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Data Setup
1. **Download dataset**: The script automatically downloads the UCI Online Retail dataset
2. **Run preprocessing**: 
   ```bash
   python scripts/data_preprocessing.py
   ```
3. **Run segmentation**:
   ```bash
   python scripts/segmentation.py
   ```

## Usage

### 1. Data Preprocessing
The preprocessing script (`scripts/data_preprocessing.py`) performs:
- Removes missing customer IDs
- Filters out negative quantities and prices
- Removes cancellation transactions
- Handles missing descriptions
- Removes outliers (99th percentile)
- Calculates total transaction amounts

**Output**: `data/processed/cleaned_retail.csv`

### 2. Customer Segmentation
The segmentation script (`scripts/segmentation.py`) performs:
- RFM metric calculation
- Optimal cluster number determination
- K-means clustering
- Segment analysis and naming

**Outputs**:
- `data/processed/customer_segments.csv` - Individual customer RFM scores and segments
- `data/processed/segment_summary.csv` - Segment-level statistics
- `data/processed/segment_monthly_revenue.csv` - Monthly revenue trends by segment

### 3. Tableau Dashboard
The processed data is ready for Tableau analysis with:
- **Revenue by Segment** (Bar chart)
- **Revenue Share** (Pie chart)
- **Monthly Revenue Trends** (Line chart)
- **Customer Distribution** (Scatter plot)

## Expected Customer Segments

Based on RFM analysis, customers are typically segmented as:

1. **Champions** - High recency, frequency, and monetary value
2. **Loyal Customers** - Good recency and frequency, moderate spending
3. **At Risk** - Declining recency, good historical value
4. **Can't Lose** - Low recency, high historical value
5. **About to Sleep** - Low recency, moderate historical value
6. **Lost** - Very low recency, low historical value

## Business Insights

### Marketing Recommendations
- **Champions**: VIP programs, early access to new products
- **Loyal Customers**: Loyalty rewards, referral programs
- **At Risk**: Re-engagement campaigns, special offers
- **Can't Lose**: Win-back campaigns, personalized outreach
- **About to Sleep**: Reactivation emails, limited-time offers
- **Lost**: Re-acquisition campaigns, new product introductions

### Strategic Actions
- **Customer Retention**: Focus on "At Risk" and "Can't Lose" segments
- **Revenue Growth**: Target "Loyal Customers" for upselling
- **Resource Allocation**: Prioritize high-value segments for premium services
- **Product Development**: Use segment insights for feature prioritization

## Technical Details

### Clustering Algorithm
- **Method**: K-means clustering
- **Feature Scaling**: StandardScaler (z-score normalization)
- **Optimal K Selection**: Silhouette score analysis
- **Random State**: Fixed for reproducibility

### Data Quality
- **Original Records**: ~541,909 transactions
- **Cleaned Records**: Varies based on data quality
- **Customer Coverage**: Focus on customers with complete transaction history

## Troubleshooting

### Common Issues
1. **Missing Dependencies**: Ensure all packages from `requirements.txt` are installed
2. **Data Download Issues**: Check internet connection and UCI repository availability
3. **Memory Issues**: For large datasets, consider processing in chunks

### Performance Tips
- Use SSD storage for faster I/O operations
- Ensure sufficient RAM for clustering operations
- Consider parallel processing for large datasets

## Contributing

This project is designed as a portfolio piece demonstrating:
- Data preprocessing and cleaning
- Customer segmentation techniques
- Business intelligence and analytics
- Tableau dashboard creation
- Actionable business insights

## License

This project is for educational and portfolio purposes. The UCI Online Retail dataset is publicly available for research use.

## Contact

For questions or feedback about this project, please refer to the project documentation or create an issue in the repository.

---

**Note**: This dashboard provides actionable insights for retail businesses to improve customer relationship management and marketing effectiveness through data-driven customer segmentation.
