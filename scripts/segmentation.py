#!/usr/bin/env python3
"""
Customer Segmentation Script for Customer Segmentation Dashboard
Performs RFM analysis and K-means clustering to segment customers
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class CustomerSegmentation:
    def __init__(self, data_path):
        """Initialize with cleaned retail data"""
        self.data_path = data_path
        self.df = None
        self.rfm_df = None
        self.segments = None
        self.scaler = StandardScaler()
        
    def load_data(self):
        """Load the cleaned retail data"""
        print("Loading cleaned retail data...")
        try:
            self.df = pd.read_csv(self.data_path)
            self.df['InvoiceDate'] = pd.to_datetime(self.df['InvoiceDate'])
            print(f"Data loaded successfully. Shape: {self.df.shape}")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def calculate_rfm(self, analysis_date=None):
        """Calculate RFM metrics for each customer"""
        print("Calculating RFM metrics...")
        
        if analysis_date is None:
            analysis_date = self.df['InvoiceDate'].max() + timedelta(days=1)
        
        self.df['TotalAmount'] = self.df['Quantity'] * self.df['UnitPrice']
        
        self.rfm_df = self.df.groupby('CustomerID').agg({
            'InvoiceDate': lambda date: (analysis_date - date.max()).days,
            'InvoiceNo': 'nunique',
            'TotalAmount': 'sum'
        })
        
        self.rfm_df.rename(columns={
            'InvoiceDate': 'Recency',
            'InvoiceNo': 'Frequency',
            'TotalAmount': 'Monetary'
        }, inplace=True)
        
        print("RFM metrics calculated.")
        
        # Calculate RFM scores (1-5 scale)
        self.calculate_rfm_scores()

    def calculate_rfm_scores(self):
        """Calculate RFM scores on a 1-5 scale"""
        print("Calculating RFM scores...")
        
        # Recency Score (1 = most recent, 5 = least recent)
        # Lower recency values get higher scores
        self.rfm_df['R_Score'] = pd.qcut(self.rfm_df['Recency'].rank(method='first'), 
                                        q=5, labels=[5,4,3,2,1]).astype(int)
        
        # Frequency Score (1 = least frequent, 5 = most frequent)
        # Higher frequency values get higher scores
        self.rfm_df['F_Score'] = pd.qcut(self.rfm_df['Frequency'].rank(method='first'), 
                                        q=5, labels=[1,2,3,4,5]).astype(int)
        
        # Monetary Score (1 = lowest monetary, 5 = highest monetary)
        # Higher monetary values get higher scores
        self.rfm_df['M_Score'] = pd.qcut(self.rfm_df['Monetary'].rank(method='first'), 
                                        q=5, labels=[1,2,3,4,5]).astype(int)
        
        # Combined RFM Score (concatenated string)
        self.rfm_df['RFM_Score'] = (self.rfm_df['R_Score'].astype(str) + 
                                   self.rfm_df['F_Score'].astype(str) + 
                                   self.rfm_df['M_Score'].astype(str))
        
        # Overall RFM Score (sum of individual scores)
        self.rfm_df['RFM_Total_Score'] = (self.rfm_df['R_Score'] + 
                                         self.rfm_df['F_Score'] + 
                                         self.rfm_df['M_Score'])
        
        print("RFM scores calculated successfully.")

    def find_optimal_k(self, max_k=10):
        """Find the optimal number of clusters using the Elbow Method"""
        print(f"Finding optimal number of clusters (max_k={max_k})...")
        
        rfm_scaled = self.scaler.fit_transform(self.rfm_df[['Recency', 'Frequency', 'Monetary']])
        
        wcss = []
        for i in range(1, max_k + 1):
            kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
            kmeans.fit(rfm_scaled)
            wcss.append(kmeans.inertia_)
            
        # Heuristic to find the elbow point
        # We calculate the difference in WCSS and find where the rate of change slows down
        wcss_diff = np.diff(wcss)
        wcss_diff2 = np.diff(wcss_diff)
        
        # Optimal k is where the second derivative (acceleration) is maximum
        optimal_k = np.argmax(wcss_diff2) + 2  # +2 because diff reduces index by 2
        print(f"Optimal number of clusters found: {optimal_k}")
        
        # For this project, we will use a predefined number of segments for business clarity
        # Let's override and use 6 for the desired segmentation.
        predefined_k = 6
        print(f"Overriding with predefined number of clusters for business context: {predefined_k}")
        
        return predefined_k, wcss


    def perform_clustering(self, n_clusters):
        """Perform K-means clustering with the given number of clusters"""
        print(f"Performing K-means clustering with {n_clusters} clusters...")
        
        rfm_scaled = self.scaler.fit_transform(self.rfm_df[['Recency', 'Frequency', 'Monetary']])
        
        kmeans = KMeans(n_clusters=n_clusters, init='k-means++', random_state=42)
        self.rfm_df['Cluster'] = kmeans.fit_predict(rfm_scaled)
        
        # Assign meaningful segment names based on cluster characteristics (e.g., RFM scores)
        # We first need to understand the clusters. Let's calculate the average RFM for each cluster.
        cluster_summary = self.rfm_df.groupby('Cluster').agg({
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': 'mean'
        }).reset_index()

        # Sort clusters based on a combination of high monetary/frequency and low recency
        cluster_summary['Score'] = cluster_summary['Monetary'] + cluster_summary['Frequency'] - cluster_summary['Recency']
        sorted_clusters = cluster_summary.sort_values('Score', ascending=False).reset_index(drop=True)
        
        # Create a mapping from cluster ID to a ranked segment name
        segment_map = {sorted_clusters.loc[i, 'Cluster']: f'Segment_{i+1}' for i in range(len(sorted_clusters))}
        
        # Define segment names based on common marketing personas
        segment_names = {
            'Segment_1': 'Champions',
            'Segment_2': 'Loyal Customers',
            'Segment_3': 'Potential Loyalists',
            'Segment_4': 'At Risk',
            'Segment_5': 'About to Sleep',
            'Segment_6': 'Lost'
        }

        # Apply the mapping
        ranked_segment_names = {cluster_id: segment_names[segment_map[cluster_id]] for cluster_id in segment_map}
        self.rfm_df['Segment'] = self.rfm_df['Cluster'].map(ranked_segment_names)

        print("Customer segments assigned.")
        self.segments = self.rfm_df
    
    def save_outputs(self, output_dir):
        """Save all processed data files"""
        print(f"Saving output files to {output_dir}...")
        
        # 1. Customer Segments (main file)
        self.segments.reset_index().to_csv(f"{output_dir}/customer_segments.csv", index=False)
        
        # 2. Segment Summary
        segment_summary = self.segments.groupby('Segment').agg(
            Customer_Count=('Recency', 'count'),
            Avg_Recency=('Recency', 'mean'),
            Avg_Frequency=('Frequency', 'mean'),
            Avg_Monetary=('Monetary', 'mean'),
            Avg_R_Score=('R_Score', 'mean'),
            Avg_F_Score=('F_Score', 'mean'),
            Avg_M_Score=('M_Score', 'mean'),
            Avg_RFM_Total_Score=('RFM_Total_Score', 'mean')
        ).reset_index()
        segment_summary.to_csv(f"{output_dir}/segment_summary.csv", index=False)
        
        # 3. Monthly Revenue by Segment
        monthly_revenue = self.df.merge(self.segments[['Segment']], on='CustomerID')
        monthly_revenue['YearMonth'] = monthly_revenue['InvoiceDate'].dt.to_period('M').astype(str)
        monthly_revenue_summary = monthly_revenue.groupby(['YearMonth', 'Segment'])['TotalAmount'].sum().reset_index()
        monthly_revenue_summary.to_csv(f"{output_dir}/segment_monthly_revenue.csv", index=False)
        
        print("All files saved successfully.")
    
    def run_analysis(self, output_dir):
        """Run the complete segmentation analysis"""
        print("Starting customer segmentation analysis...")
        
        if not self.load_data():
            return False
        
        self.calculate_rfm()
        
        # For this specific project, we want 6 clear business segments.
        optimal_k = 6
        
        self.perform_clustering(optimal_k)
        
        self.save_outputs(output_dir)
        
        print("Customer segmentation analysis completed successfully!")
        return True

def main():
    """Main execution function"""
    from pathlib import Path
    
    current_dir = Path(__file__).parent.parent
    data_path = current_dir / "data" / "processed" / "cleaned_retail.csv"
    output_dir = current_dir / "data" / "processed"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    segmentation = CustomerSegmentation(str(data_path))
    success = segmentation.run_analysis(str(output_dir))
    
    if success:
        print(f"\nAll outputs saved to: {output_dir}")
        print("Files generated:")
        print("- customer_segments.csv")
        print("- segment_summary.csv")
        print("- segment_monthly_revenue.csv")

if __name__ == "__main__":
    main()
