#!/usr/bin/env python3
"""
CSV Duplicate Row Remover

This script reads the 'Independent_Speaking_data.csv' file, identifies rows with 
identical content across all columns, removes duplicates (keeping only the first 
occurrence), and saves the cleaned data back to the same file.

Usage:
    python remove_duplicates.py
"""

import pandas as pd
import os

# Input file path (hardcoded)
INPUT_FILE = "Independent_Speaking_data.csv"


def remove_duplicates_from_csv(input_file, output_file=None):
    """
    Remove duplicate rows from a CSV file.
    
    Args:
        input_file (str): Path to the input CSV file
        output_file (str, optional): Path to the output CSV file. 
                                   If None, creates a new file with '_cleaned' suffix
    
    Returns:
        tuple: (original_count, final_count, duplicates_removed)
    """
    
    try:
        # Read the CSV file
        print(f"Reading CSV file: {input_file}")
        df = pd.read_csv(input_file)
        original_count = len(df)
        
        print(f"Original dataset shape: {df.shape}")
        print(f"Original columns: {list(df.columns)}")
        
        # Remove empty columns (especially the last one)
        print(f"\nChecking for empty columns...")
        empty_columns = []
        
        for col in df.columns:
            # Check if column is completely empty (all NaN/null values)
            if df[col].isna().all() or (df[col].astype(str).str.strip() == '').all():
                empty_columns.append(col)
        
        if empty_columns:
            print(f"Found {len(empty_columns)} empty column(s): {empty_columns}")
            df = df.drop(columns=empty_columns)
            print(f"Removed empty columns. New shape: {df.shape}")
            print(f"Remaining columns: {list(df.columns)}")
        else:
            print("No empty columns found.")
            
        # Also remove any completely empty rows that might exist
        initial_rows = len(df)
        df = df.dropna(how='all')
        empty_rows_removed = initial_rows - len(df)
        if empty_rows_removed > 0:
            print(f"Removed {empty_rows_removed} completely empty rows.")
        
        # Identify duplicates before removal
        duplicates_mask = df.duplicated()
        duplicate_count = duplicates_mask.sum()
        
        if duplicate_count > 0:
            print(f"\nFound {duplicate_count} duplicate rows")
            
            # Show some examples of duplicates (first 3)
            if duplicate_count > 0:
                print("\nExample duplicate rows:")
                duplicate_rows = df[duplicates_mask].head(3)
                for idx, (_, row) in enumerate(duplicate_rows.iterrows(), 1):
                    print(f"\nDuplicate {idx}:")
                    for col in df.columns:
                        value = str(row[col])
                        print(f"  {col}: {value[:100]}{'...' if len(value) > 100 else ''}")
        else:
            print("No duplicate rows found in the dataset.")
        
        # Remove duplicates (keep='first' keeps the first occurrence)
        df_cleaned = df.drop_duplicates(keep='first')
        final_count = len(df_cleaned)
        duplicates_removed = original_count - final_count
        
        # Use same filename as input if output not specified
        if output_file is None:
            output_file = input_file
        
        # Save the cleaned dataset
        df_cleaned.to_csv(output_file, index=False)
        
        print(f"\n=== SUMMARY ===")
        print(f"Original rows: {original_count}")
        if empty_columns:
            print(f"Empty columns removed: {len(empty_columns)}")
        if empty_rows_removed > 0:
            print(f"Empty rows removed: {empty_rows_removed}")
        print(f"Duplicate rows removed: {duplicates_removed}")
        print(f"Final rows: {final_count}")
        print(f"Final columns: {list(df_cleaned.columns)}")
        print(f"File updated: {output_file}")
        
        return original_count, final_count, duplicates_removed
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return None, None, None
    except pd.errors.EmptyDataError:
        print(f"Error: File '{input_file}' is empty.")
        return None, None, None
    except Exception as e:
        print(f"Error processing file: {str(e)}")
        return None, None, None


def main():
    """Main function to execute the duplicate removal process."""
    
    input_file = INPUT_FILE
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' does not exist.")
        print("Please make sure 'Independent_Speaking_data.csv' is in the same directory as this script.")
        return
    
    print(f"Processing file: {input_file}")
    print("Note: The cleaned data will overwrite the original file.")
    
    # Ask for confirmation before overwriting
    response = input("Do you want to continue? (y/n): ").strip().lower()
    if response not in ['y', 'yes']:
        print("Operation cancelled.")
        return
    
    # Remove duplicates (will save to same filename)
    original, final, removed = remove_duplicates_from_csv(input_file)
    
    if removed is not None:
        if removed > 0:
            print(f"\n✅ Successfully removed {removed} duplicate rows!")
            print(f"Original file has been updated with clean data.")
        else:
            print(f"\n✅ No duplicates found. File was already clean!")


if __name__ == "__main__":
    main()