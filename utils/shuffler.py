import pandas as pd
import numpy as np

def shuffle_csv_rows(input_file, output_file=None):
    """
    Randomly shuffle the rows of a CSV file.
    
    Parameters:
    input_file (str): Path to the input CSV file
    output_file (str, optional): Path to save the shuffled CSV. If None, saves as 'shuffled_' + input_file
    
    Returns:
    pandas.DataFrame: The shuffled dataframe
    """
    
    # Read the CSV file
    print(f"Reading {input_file}...")
    df = pd.read_csv(input_file)
    
    print(f"Original data shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Set random seed for reproducibility (optional - remove if you want different results each time)
    np.random.seed(42)
    
    # Shuffle the rows randomly
    shuffled_df = df.sample(frac=1.0, random_state=42).reset_index(drop=True)
    
    # Determine output filename
    if output_file is None:
        output_file = f"shuffled_{input_file}"
    
    # Save the shuffled data
    shuffled_df.to_csv(output_file, index=False)
    print(f"Shuffled data saved to: {output_file}")
    
    # Display first few rows of original and shuffled data for comparison
    print("\nFirst 5 rows of original data:")
    print(df.head())
    
    print("\nFirst 5 rows of shuffled data:")
    print(shuffled_df.head())
    
    return shuffled_df

# Alternative function without setting random seed (for completely random results each time)
def shuffle_csv_rows_random(input_file, output_file=None):
    """
    Randomly shuffle the rows of a CSV file with completely random results each time.
    """
    
    # Read the CSV file
    print(f"Reading {input_file}...")
    df = pd.read_csv(input_file)
    
    print(f"Original data shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Shuffle the rows randomly (no seed for different results each time)
    shuffled_df = df.sample(frac=1.0).reset_index(drop=True)
    
    # Determine output filename
    if output_file is None:
        output_file = f"shuffled_{input_file}"
    
    # Save the shuffled data
    shuffled_df.to_csv(output_file, index=False)
    print(f"Shuffled data saved to: {output_file}")
    
    return shuffled_df

# Usage examples:
if __name__ == "__main__":
    # Option 1: Shuffle with reproducible results (same shuffle each time)
    input_filename = "Independent_Speaking_data3.csv"
    shuffled_data = shuffle_csv_rows(input_filename)
    
    # Option 2: Shuffle with completely random results each time
    # shuffled_data = shuffle_csv_rows_random(input_filename)
    
    # Option 3: Specify custom output filename
    # shuffled_data = shuffle_csv_rows(input_filename, "my_shuffled_data.csv")
    
    print(f"\nShuffling complete! Total rows: {len(shuffled_data)}")