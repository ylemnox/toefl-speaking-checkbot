import csv
import os

def wrap_with_quotes_if_needed(value):
    """
    Wrap a value with quotes if it's not already wrapped.
    
    Args:
        value (str): The value to check and potentially wrap
    
    Returns:
        str: The value wrapped with quotes if needed
    """
    if not isinstance(value, str):
        value = str(value)
    
    # Check if the value is already wrapped with quotes
    if value.startswith('"') and value.endswith('"'):
        return value
    else:
        # Wrap with quotes, escaping any existing quotes inside
        escaped_value = value.replace('"', '""')
        return f'"{escaped_value}"'

def process_csv_file(input_file, output_file=None):
    """
    Process a CSV file to ensure the first and second columns are properly quoted.
    
    Args:
        input_file (str): Path to the input CSV file
        output_file (str): Path to the output CSV file (optional)
    """
    if output_file is None:
        # Create output filename by adding '_processed' before the extension
        base_name, ext = os.path.splitext(input_file)
        output_file = f"{base_name}_processed{ext}"
    
    rows_processed = 0
    
    try:
        with open(input_file, 'r', encoding='utf-8', newline='') as infile:
            # Read the CSV file
            reader = csv.reader(infile)
            
            # Store all rows
            all_rows = []
            header = next(reader)  # Read header
            all_rows.append(header)
            
            # Process each data row
            for row in reader:
                if len(row) >= 2:  # Make sure we have at least 2 columns
                    # Process first column (index 0)
                    row[0] = wrap_with_quotes_if_needed(row[0])
                    
                    # Process second column (index 1)
                    row[1] = wrap_with_quotes_if_needed(row[1])
                
                all_rows.append(row)
                rows_processed += 1
        
        # Write the processed data to output file
        with open(output_file, 'w', encoding='utf-8', newline='') as outfile:
            writer = csv.writer(outfile, quoting=csv.QUOTE_MINIMAL)
            writer.writerows(all_rows)
        
        print(f"Successfully processed {rows_processed} rows")
        print(f"Output saved to: {output_file}")
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
    except Exception as e:
        print(f"Error processing file: {str(e)}")

def main():
    """Main function to run the script."""
    input_file = "preprocessed_data.csv"
    
    # Check if the input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return
    
    print(f"Processing file: {input_file}")
    print("Checking first and second columns for proper quote wrapping...")
    
    # Process the CSV file
    process_csv_file(input_file)
    
    print("Processing complete!")

if __name__ == "__main__":
    main()