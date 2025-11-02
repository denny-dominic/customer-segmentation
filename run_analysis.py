#!/usr/bin/env python3
"""
Main Execution Script for Customer Segmentation Dashboard
Runs the complete pipeline from data preprocessing to segmentation analysis
"""

import os
import sys
from pathlib import Path
import subprocess
import time

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def print_step(step_num, step_name):
    """Print a formatted step"""
    print(f"\n[Step {step_num}] {step_name}")
    print("-" * 40)

def check_file_exists(file_path):
    """Check if a file exists and return its size"""
    if os.path.exists(file_path):
        size = os.path.getsize(file_path)
        return True, size
    return False, 0

def run_script(script_path, description):
    """Run a Python script and return success status"""
    print(f"Running {description}...")
    try:
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=True, text=True, check=True)
        print("[OK] Completed successfully")
        if result.stdout:
            print("Output:")
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed with error code {e.returncode}")
        if e.stderr:
            print("Error output:")
            print(e.stderr)
        return False
    except FileNotFoundError:
        print(f"[ERROR] Script not found: {script_path}")
        return False

def main():
    """Main execution function"""
    print_header("Customer Segmentation Dashboard - Complete Pipeline")
    
    # Get current directory
    current_dir = Path(__file__).parent
    print(f"Working directory: {current_dir}")
    
    # Check if required directories exist
    required_dirs = ['data/raw', 'data/processed', 'scripts', 'reports', 'tableau']
    for dir_path in required_dirs:
        full_path = current_dir / dir_path
        if not full_path.exists():
            print(f"Creating directory: {full_path}")
            full_path.mkdir(parents=True, exist_ok=True)
    
    # Step 1: Check if raw data exists
    print_step(1, "Checking Raw Data")
    raw_data_path = current_dir / "data" / "raw" / "Online Retail.xlsx"
    data_exists, data_size = check_file_exists(raw_data_path)
    
    if data_exists:
        print(f"[OK] Raw data found: {raw_data_path}")
        print(f"  File size: {data_size / (1024*1024):.2f} MB")
    else:
        print("[ERROR] Raw data not found. Please ensure 'Online Retail.xlsx' is in data/raw/")
        print("  You can download it from: https://archive.ics.uci.edu/ml/machine-learning-databases/00352/")
        return False
    
    # Step 2: Run data preprocessing
    print_step(2, "Data Preprocessing")
    preprocessing_script = current_dir / "scripts" / "data_preprocessing.py"
    
    if not preprocessing_script.exists():
        print(f"[ERROR] Preprocessing script not found: {preprocessing_script}")
        return False
    
    if not run_script(preprocessing_script, "Data Preprocessing"):
        print("Data preprocessing failed. Stopping pipeline.")
        return False
    
    # Check if cleaned data was created
    cleaned_data_path = current_dir / "data" / "processed" / "cleaned_retail.csv"
    if not check_file_exists(cleaned_data_path)[0]:
        print("[ERROR] Cleaned data not created. Stopping pipeline.")
        return False
    
    print(f"[OK] Cleaned data created: {cleaned_data_path}")
    
    # Step 3: Run customer segmentation
    print_step(3, "Customer Segmentation Analysis")
    segmentation_script = current_dir / "scripts" / "segmentation.py"
    
    if not segmentation_script.exists():
        print(f"[ERROR] Segmentation script not found: {segmentation_script}")
        return False
    
    if not run_script(segmentation_script, "Customer Segmentation"):
        print("Customer segmentation failed. Stopping pipeline.")
        return False
    
    # Check if segmentation outputs were created
    required_outputs = [
        "customer_segments.csv",
        "segment_summary.csv", 
        "segment_monthly_revenue.csv"
    ]
    
    print("\nChecking segmentation outputs...")
    all_outputs_created = True
    for output_file in required_outputs:
        output_path = current_dir / "data" / "processed" / output_file
        exists, size = check_file_exists(output_path)
        if exists:
            print(f"[OK] {output_file}: {size / 1024:.2f} KB")
        else:
            print(f"[ERROR] {output_file}: Not found")
            all_outputs_created = False
    
    if not all_outputs_created:
        print("Some segmentation outputs are missing. Pipeline may have failed.")
        return False
    
    # Step 4: Generate summary report
    print_step(4, "Generating Summary Report")
    
    # Create a simple summary report
    summary_report_path = current_dir / "reports" / "pipeline_summary.txt"
    
    try:
        with open(summary_report_path, 'w') as f:
            f.write("Customer Segmentation Pipeline Summary\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Execution Date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Working Directory: {current_dir}\n\n")
            
            f.write("Files Generated:\n")
            f.write("-" * 20 + "\n")
            
            # List all generated files
            processed_dir = current_dir / "data" / "processed"
            if processed_dir.exists():
                for file_path in processed_dir.glob("*.csv"):
                    size = file_path.stat().st_size
                    f.write(f"- {file_path.name}: {size / 1024:.2f} KB\n")
            
            f.write("\nPipeline Status: COMPLETED SUCCESSFULLY\n")
            f.write("\nNext Steps:\n")
            f.write("1. Review the generated CSV files in data/processed/\n")
            f.write("2. Use the data to create Tableau visualizations\n")
            f.write("3. Implement marketing strategies based on segments\n")
            f.write("4. Monitor segment performance over time\n")
        
        print(f"[OK] Summary report created: {summary_report_path}")
        
    except Exception as e:
        print(f"[ERROR] Failed to create summary report: {e}")
    
    # Step 5: Final status
    print_step(5, "Pipeline Completion")
    print("[OK] Customer Segmentation Pipeline completed successfully!")
    print("\nGenerated Files:")
    
    # List all files in processed directory
    processed_dir = current_dir / "data" / "processed"
    if processed_dir.exists():
        for file_path in processed_dir.glob("*.csv"):
            size = file_path.stat().st_size
            print(f"  - {file_path.name} ({size / 1024:.2f} KB)")
    
    print("\nNext Steps:")
    print("1. Open the generated CSV files in Tableau")
    print("2. Create visualizations based on the dashboard specification")
    print("3. Review the detailed report in reports/customer_segmentation_report.md")
    print("4. Implement marketing strategies for each customer segment")
    
    print_header("Pipeline Complete!")
    return True

if __name__ == "__main__":
    try:
        success = main()
        if success:
            print("\n[SUCCESS] All tasks completed successfully!")
            sys.exit(0)
        else:
            print("\n[ERROR] Pipeline failed. Please check the errors above.")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n[WARNING] Pipeline interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[CRITICAL] Unexpected error: {e}")
        sys.exit(1)
