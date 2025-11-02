#!/usr/bin/env python3
"""
Visualization Generation Script for Customer Segmentation Dashboard
Creates sample charts and graphs for the dashboard
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

def setup_plotting():
    """Setup plotting style and parameters"""
    plt.style.use('default')
    sns.set_palette("husl")
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 10
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 12

def create_revenue_by_segment_chart(data_path, output_dir):
    """Create revenue by segment bar chart"""
    print("Creating revenue by segment chart...")
    
    # Load segment summary data
    segment_data = pd.read_csv(data_path / "segment_summary.csv")
    
    plt.figure(figsize=(12, 8))
    
    # Create bar chart
    bars = plt.bar(segment_data['Segment'], segment_data['Avg_Monetary'], 
                   color=sns.color_palette("husl", len(segment_data)))
    
    # Customize chart
    plt.title('Average Revenue by Customer Segment', fontweight='bold', pad=20)
    plt.xlabel('Customer Segment', fontweight='bold')
    plt.ylabel('Average Revenue (£)', fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'£{height:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    # Save chart
    output_path = output_dir / "revenue_by_segment.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Chart saved: {output_path}")
    return output_path

def create_revenue_share_pie_chart(data_path, output_dir):
    """Create revenue share pie chart"""
    print("Creating revenue share pie chart...")
    
    # Load segment summary data
    segment_data = pd.read_csv(data_path / "segment_summary.csv")
    
    # Calculate total revenue per segment
    segment_data['Total_Revenue'] = segment_data['Customer_Count'] * segment_data['Avg_Monetary']
    
    plt.figure(figsize=(10, 8))
    
    # Create pie chart
    colors = sns.color_palette("husl", len(segment_data))
    wedges, texts, autotexts = plt.pie(segment_data['Total_Revenue'], 
                                       labels=segment_data['Segment'],
                                       autopct='%1.1f%%',
                                       colors=colors,
                                       startangle=90)
    
    # Customize chart
    plt.title('Revenue Share by Customer Segment', fontweight='bold', pad=20)
    
    # Enhance text appearance
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.axis('equal')
    
    # Save chart
    output_path = output_dir / "revenue_share_pie.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Chart saved: {output_path}")
    return output_path

def create_monthly_trends_chart(data_path, output_dir):
    """Create monthly revenue trends line chart"""
    print("Creating monthly trends chart...")
    
    # Load monthly revenue data
    monthly_data = pd.read_csv(data_path / "segment_monthly_revenue.csv")
    
    # Convert YearMonth to datetime for proper sorting
    monthly_data['YearMonth'] = pd.to_datetime(monthly_data['YearMonth'])
    
    plt.figure(figsize=(14, 8))
    
    # Create line chart for each segment
    segments = monthly_data['Segment'].unique()
    colors = sns.color_palette("husl", len(segments))
    
    for i, segment in enumerate(segments):
        segment_data = monthly_data[monthly_data['Segment'] == segment].sort_values('YearMonth')
        plt.plot(segment_data['YearMonth'], segment_data['TotalAmount'], 
                marker='o', linewidth=2, markersize=6, label=segment, color=colors[i])
    
    # Customize chart
    plt.title('Monthly Revenue Trends by Customer Segment', fontweight='bold', pad=20)
    plt.xlabel('Month', fontweight='bold')
    plt.ylabel('Revenue (£)', fontweight='bold')
    plt.legend(title='Customer Segment', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    # Format y-axis
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    
    plt.tight_layout()
    
    # Save chart
    output_path = output_dir / "monthly_trends.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Chart saved: {output_path}")
    return output_path

def create_customer_distribution_scatter(data_path, output_dir):
    """Create customer distribution scatter plot"""
    print("Creating customer distribution scatter plot...")
    
    # Load customer segments data
    customer_data = pd.read_csv(data_path / "customer_segments.csv")
    
    plt.figure(figsize=(12, 8))
    
    # Create scatter plot
    segments = customer_data['Segment'].unique()
    colors = sns.color_palette("husl", len(segments))
    
    for i, segment in enumerate(segments):
        segment_data = customer_data[customer_data['Segment'] == segment]
        plt.scatter(segment_data['Recency'], segment_data['Monetary'], 
                   alpha=0.6, s=50, label=segment, color=colors[i])
    
    # Customize chart
    plt.title('Customer Distribution by Recency and Monetary Value', fontweight='bold', pad=20)
    plt.xlabel('Recency (Days since last purchase)', fontweight='bold')
    plt.ylabel('Monetary Value (£)', fontweight='bold')
    plt.legend(title='Customer Segment', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    
    # Format axes
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    
    plt.tight_layout()
    
    # Save chart
    output_path = output_dir / "customer_distribution_scatter.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Chart saved: {output_path}")
    return output_path

def create_segment_performance_table(data_path, output_dir):
    """Create segment performance summary table"""
    print("Creating segment performance table...")
    
    # Load segment summary data
    segment_data = pd.read_csv(data_path / "segment_summary.csv")
    
    # Create a formatted table
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.axis('tight')
    ax.axis('off')
    
    # Prepare data for table
    table_data = segment_data[['Segment', 'Customer_Count', 'Avg_Recency', 
                               'Avg_Frequency', 'Avg_Monetary', 'Avg_RFM_Score']].copy()
    
    # Format monetary values
    table_data['Avg_Monetary'] = table_data['Avg_Monetary'].apply(lambda x: f'£{x:,.0f}')
    table_data['Avg_Recency'] = table_data['Avg_Recency'].apply(lambda x: f'{x:.0f} days')
    table_data['Avg_Frequency'] = table_data['Avg_Frequency'].apply(lambda x: f'{x:.1f}')
    table_data['Avg_RFM_Score'] = table_data['Avg_RFM_Score'].apply(lambda x: f'{x:.1f}')
    
    # Rename columns for display
    table_data.columns = ['Segment', 'Customer Count', 'Avg Recency', 
                          'Avg Frequency', 'Avg Monetary', 'Avg RFM Score']
    
    # Create table
    table = ax.table(cellText=table_data.values, colLabels=table_data.columns,
                     cellLoc='center', loc='center')
    
    # Style the table
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.5)
    
    # Style header row
    for i in range(len(table_data.columns)):
        table[(0, i)].set_facecolor('#4CAF50')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Style data rows
    for i in range(1, len(table_data) + 1):
        for j in range(len(table_data.columns)):
            if i % 2 == 0:
                table[(i, j)].set_facecolor('#f0f0f0')
    
    plt.title('Customer Segment Performance Summary', fontweight='bold', pad=20)
    
    # Save chart
    output_path = output_dir / "segment_performance_table.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Table saved: {output_path}")
    return output_path

def main():
    """Main execution function"""
    print("Customer Segmentation Dashboard - Visualization Generation")
    print("=" * 60)
    
    # Setup paths
    current_dir = Path(__file__).parent.parent
    data_path = current_dir / "data" / "processed"
    output_dir = current_dir / "visuals"
    
    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Check if required data files exist
    required_files = [
        "segment_summary.csv",
        "segment_monthly_revenue.csv", 
        "customer_segments.csv"
    ]
    
    missing_files = []
    for file_name in required_files:
        if not (data_path / file_name).exists():
            missing_files.append(file_name)
    
    if missing_files:
        print(f"❌ Missing required data files: {missing_files}")
        print("Please run the segmentation analysis first.")
        return False
    
    # Setup plotting
    setup_plotting()
    
    # Generate all visualizations
    try:
        charts_created = []
        
        # Revenue by segment bar chart
        charts_created.append(create_revenue_by_segment_chart(data_path, output_dir))
        
        # Revenue share pie chart
        charts_created.append(create_revenue_share_pie_chart(data_path, output_dir))
        
        # Monthly trends line chart
        charts_created.append(create_monthly_trends_chart(data_path, output_dir))
        
        # Customer distribution scatter plot
        charts_created.append(create_customer_distribution_scatter(data_path, output_dir))
        
        # Segment performance table
        charts_created.append(create_segment_performance_table(data_path, output_dir))
        
        print(f"\n✅ All visualizations generated successfully!")
        print(f"📁 Output directory: {output_dir}")
        print(f"📊 Charts created: {len(charts_created)}")
        
        for chart_path in charts_created:
            print(f"  - {chart_path.name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error generating visualizations: {e}")
        return False

if __name__ == "__main__":
    main()

