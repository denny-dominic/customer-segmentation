# Tableau Dashboard Setup Instructions
## Customer Segmentation Dashboard

### Prerequisites
- Tableau Desktop (version 2021.1 or later recommended)
- Access to the processed CSV files from the segmentation analysis

### Data Sources Setup

#### 1. Connect to Customer Segments Data
1. Open Tableau Desktop
2. Click "Connect to Data" → "Text file"
3. Navigate to `data/processed/customer_segments.csv`
4. Click "Open"
5. Verify the data preview shows:
   - CustomerID (Integer)
   - Recency (Integer)
   - Frequency (Integer)
   - Monetary (Float)
   - R_Score (Integer)
   - F_Score (Integer)
   - M_Score (Integer)
   - RFM_Score (Integer)
   - Cluster (Integer)
   - Segment (String)

#### 2. Connect to Segment Summary Data
1. Click "Add" → "Text file"
2. Navigate to `data/processed/segment_summary.csv`
3. Click "Open"
4. Verify the data preview shows:
   - Segment (String)
   - Customer_Count (Integer)
   - Avg_Recency (Float)
   - Avg_Frequency (Float)
   - Avg_Monetary (Float)
   - Avg_RFM_Score (Float)

#### 3. Connect to Monthly Revenue Data
1. Click "Add" → "Text file"
2. Navigate to `data/processed/segment_monthly_revenue.csv`
3. Click "Open"
4. Verify the data preview shows:
   - YearMonth (String)
   - Segment (String)
   - TotalAmount (Float)

### Dashboard Layout Creation

#### Step 1: Create the Main Dashboard
1. Click "Dashboard" → "New Dashboard"
2. Set dashboard size to "Automatic" or "Fixed" (1200x800 recommended)
3. Name the dashboard "Customer Segmentation Dashboard"

#### Step 2: Create Key Metrics (Left Panel)

##### Total Customers KPI
1. Create a new sheet named "Total Customers"
2. Drag "CustomerID" to "Detail" (Count)
3. Format as a large number with trend indicator
4. Add to dashboard in top-left position

##### Total Revenue KPI
1. Create a new sheet named "Total Revenue"
2. Drag "Monetary" to "Detail" (Sum)
3. Format as currency with trend indicator
4. Add to dashboard below Total Customers

##### Average RFM Score KPI
1. Create a new sheet named "Average RFM Score"
2. Drag "RFM_Score" to "Detail" (Average)
3. Format as decimal with trend indicator
4. Add to dashboard below Total Revenue

#### Step 3: Create Primary Visualizations (Center Panel)

##### Revenue by Segment Bar Chart
1. Create a new sheet named "Revenue by Segment"
2. Drag "Segment" to "Columns"
3. Drag "Monetary" to "Rows" (Sum)
4. Drag "CustomerID" to "Size" (Count)
5. Drag "Segment" to "Color"
6. Format:
   - Add value labels on bars
   - Use consistent color scheme
   - Add grid lines
7. Add to dashboard in center position

##### Revenue Share Pie Chart
1. Create a new sheet named "Revenue Share"
2. Drag "Segment" to "Color"
3. Drag "Monetary" to "Size" (Sum)
4. Drag "Segment" to "Label"
5. Format:
   - Show percentages
   - Use consistent color scheme
   - Add segment names
6. Add to dashboard below bar chart

#### Step 4: Create Secondary Visualizations (Right Panel)

##### Monthly Revenue Trends Line Chart
1. Create a new sheet named "Monthly Trends"
2. Drag "YearMonth" to "Columns"
3. Drag "TotalAmount" to "Rows" (Sum)
4. Drag "Segment" to "Color"
5. Format:
   - Use line chart type
   - Add markers
   - Use consistent color scheme
   - Add grid lines
6. Add to dashboard in right panel

##### Customer Distribution Scatter Plot
1. Create a new sheet named "Customer Distribution"
2. Drag "Recency" to "Columns"
3. Drag "Monetary" to "Rows"
4. Drag "Segment" to "Color"
5. Drag "Frequency" to "Size"
6. Format:
   - Use scatter plot type
   - Adjust transparency
   - Use consistent color scheme
   - Add grid lines
7. Add to dashboard below line chart

#### Step 5: Create Detailed Analysis (Bottom Panel)

##### Segment Performance Table
1. Create a new sheet named "Segment Performance"
2. Drag "Segment" to "Rows"
3. Drag "Customer_Count", "Avg_Recency", "Avg_Frequency", "Avg_Monetary", "Avg_RFM_Score" to "Columns"
4. Format:
   - Use text table type
   - Add conditional formatting
   - Sort by customer count (descending)
5. Add to dashboard in bottom position

### Interactive Features Setup

#### Filters
1. **Date Range Filter**:
   - Right-click on "YearMonth" field
   - Select "Show Filter"
   - Format as date range slider

2. **Segment Filter**:
   - Right-click on "Segment" field
   - Select "Show Filter"
   - Format as multi-select dropdown

3. **Country Filter** (if available):
   - Right-click on "Country" field
   - Select "Show Filter"
   - Format as single-select dropdown

#### Actions
1. **Drill-down Action**:
   - Select "Segment" sheet
   - Click "Dashboard" → "Actions"
   - Add "Filter" action to show customer details

2. **Cross-filtering**:
   - Enable cross-filtering between all charts
   - Set default behavior to "Show all values"

### Color Scheme Implementation

#### Segment Color Mapping
1. **Champions**: Green (#2E8B57)
2. **Loyal Customers**: Blue (#4169E1)
3. **At Risk**: Orange (#FF8C00)
4. **Can't Lose**: Red (#DC143C)
5. **About to Sleep**: Yellow (#FFD700)
6. **Lost**: Gray (#808080)

#### Implementation Steps
1. Select any chart with segment colors
2. Click on color legend
3. Click "Edit Colors"
4. Manually assign colors to each segment
5. Apply to all charts for consistency

### Dashboard Styling

#### Header Section
1. Add title text: "Customer Segmentation Dashboard"
2. Add subtitle: "RFM Analysis & Revenue Insights"
3. Format with company branding colors
4. Add date/time stamp

#### Layout Optimization
1. Use consistent spacing between elements
2. Align charts and KPIs properly
3. Ensure responsive design for different screen sizes
4. Add borders and shadows for visual separation

### Performance Optimization

#### Data Extracts
1. Convert all data sources to extracts (.tde or .hyper)
2. Set refresh schedule if needed
3. Optimize extract filters

#### Chart Optimization
1. Limit data points in scatter plots
2. Use appropriate aggregation levels
3. Implement data sampling for large datasets

### Testing and Validation

#### Functionality Testing
1. Test all filters and actions
2. Verify cross-filtering works correctly
3. Check drill-down functionality
4. Test export capabilities

#### Data Validation
1. Verify calculations are correct
2. Check for data inconsistencies
3. Validate segment assignments
4. Confirm revenue calculations

### Final Steps

#### Dashboard Publication
1. Save the workbook as `.twbx` format
2. Test in Tableau Server/Online if applicable
3. Create user documentation
4. Set up access permissions

#### Maintenance
1. Schedule regular data refreshes
2. Monitor dashboard performance
3. Collect user feedback
4. Plan future enhancements

### Troubleshooting

#### Common Issues
1. **Data Connection Errors**: Verify file paths and formats
2. **Performance Issues**: Convert to extracts, optimize calculations
3. **Color Inconsistencies**: Apply color scheme to all charts
4. **Filter Problems**: Check data types and relationships

#### Support Resources
- Tableau Help Documentation
- Community Forums
- Training Materials
- Technical Support

---

**Note**: These instructions provide a comprehensive guide for creating the Tableau dashboard. Adjust the specific steps based on your Tableau version and requirements.

