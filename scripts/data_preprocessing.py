#!/usr/bin/env python3
"""
Data Preprocessing Script for Customer Segmentation Dashboard
Cleans the UCI Online Retail dataset for analysis
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path

def load_data(file_path):
    """Load the Online Retail dataset"""
    print(f"Loading data from {file_path}")
    try:
        df = pd.read_excel(file_path)
        print(f"Data loaded successfully. Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def clean_data(df):
    """Clean the dataset by removing invalid records"""
    print("Starting data cleaning process...")
    
    # Store original shape
    original_shape = df.shape
    print(f"Original dataset shape: {original_shape}")
    
    # Remove rows with missing CustomerID
    df_clean = df.dropna(subset=['CustomerID'])
    print(f"After removing missing CustomerID: {df_clean.shape}")
    
    # Remove rows with negative or zero quantities
    df_clean = df_clean[df_clean['Quantity'] > 0]
    print(f"After removing negative/zero quantities: {df_clean.shape}")
    
    # Remove rows with negative or zero prices
    df_clean = df_clean[df_clean['UnitPrice'] > 0]
    print(f"After removing negative/zero prices: {df_clean.shape}")
    
    # Remove cancellation transactions (Invoice numbers starting with 'C')
    df_clean = df_clean[~df_clean['InvoiceNo'].astype(str).str.startswith('C')]
    print(f"After removing cancellations: {df_clean.shape}")
    
    # Remove rows with missing descriptions
    df_clean = df_clean.dropna(subset=['Description'])
    print(f"After removing missing descriptions: {df_clean.shape}")
    
    # Convert CustomerID to integer
    df_clean['CustomerID'] = df_clean['CustomerID'].astype(int)
    
    # Convert InvoiceDate to datetime
    df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])
    
    # Calculate total amount for each transaction
    df_clean['TotalAmount'] = df_clean['Quantity'] * df_clean['UnitPrice']
    
    # Remove outliers (transactions with extremely high amounts)
    q99 = df_clean['TotalAmount'].quantile(0.99)
    df_clean = df_clean[df_clean['TotalAmount'] <= q99]
    print(f"After removing outliers (99th percentile): {df_clean.shape}")
    
    # Final cleaning summary
    removed_rows = original_shape[0] - df_clean.shape[0]
    print(f"\nCleaning complete!")
    print(f"Removed {removed_rows} rows ({removed_rows/original_shape[0]*100:.1f}%)")
    print(f"Final dataset shape: {df_clean.shape}")
    
    return df_clean

def save_cleaned_data(df, output_path):
    """Save the cleaned dataset"""
    print(f"Saving cleaned data to {output_path}")
    try:
        df.to_csv(output_path, index=False)
        print("Cleaned data saved successfully!")
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def main():
    """Main execution function"""
    # Define paths
    current_dir = Path(__file__).parent.parent
    raw_data_path = current_dir / "data" / "raw" / "Online Retail.xlsx"
    output_path = current_dir / "data" / "processed" / "cleaned_retail.csv"
    
    # Ensure output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Load data
    df = load_data(raw_data_path)
    if df is None:
        return
    
    # Display initial data info
    print("\nInitial dataset info:")
    print(f"Columns: {list(df.columns)}")
    print(f"Data types:\n{df.dtypes}")
    print(f"Missing values:\n{df.isnull().sum()}")
    
    # Clean data
    df_clean = clean_data(df)
    
    # Display cleaned data info
    print("\nCleaned dataset info:")
    print(f"Data types:\n{df_clean.dtypes}")
    print(f"Missing values:\n{df_clean.isnull().sum()}")
    print(f"Sample data:\n{df_clean.head()}")
    
    # Save cleaned data
    success = save_cleaned_data(df_clean, output_path)
    
    if success:
        print(f"\nData preprocessing completed successfully!")
        print(f"Cleaned data saved to: {output_path}")
    else:
        print("Data preprocessing failed!")

if __name__ == "__main__":
    main()
