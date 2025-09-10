"""
Utilities for file operations, including finding files and CSV writing.
"""

import os
import csv
from typing import List, Dict, Any
import pandas as pd
from openpyxl import load_workbook


def get_map_names(file_path: str) -> List[str]:
    """
    Read map names from a text file, one per line.
    
    Args:
        file_path: Path to the text file containing map names
        
    Returns:
        List of map names
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            map_names = [line.strip() for line in f if line.strip()]
        return map_names
    except IOError as e:
        print(f"Error reading map names from {file_path}: {e}")
        return []
    


def read_excel_columns(file_path, sheet_name="Sheet1", columns=["Company Name", "Website URL"], new_columns=["name", "url"]):
    """
    Reads specific columns from a given Excel sheet into a pandas DataFrame.

    Parameters
    ----------
    file_path : str
        Path to the Excel file (.xlsx, .xls).
    sheet_name : str, optional
        Name of the sheet to read. If None, the first sheet is used.
    columns : list, optional
        List of column names (or letters) to read. If None, all columns are read.
    new_columns : list, optional
        List of new column names to rename the selected columns.

    Returns
    -------
    pd.DataFrame
        A DataFrame with the requested data.
    """
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        usecols=columns  # can be list of names (["A", "C"]) or labels (["Name", "Age"])
    )
    if new_columns and len(new_columns) == len(columns):
        df.columns = new_columns


    return df.dropna(how='all')  # Drop rows where all elements are NaN


def write_columns_to_excel(file_path, data, sheet_name="Sheet1", columns=["Map", "Vertical", "Impact Mechanism"]):
    """
    Write values from a pandas DataFrame into specific existing columns
    of an existing Excel sheet, preserving all other formatting.

    Parameters
    ----------
    file_path : str
        Path to the Excel file (.xlsx).
    data : pd.DataFrame
        DataFrame containing values to write (must align row-wise).
    sheet_name : str
        Name of the sheet to update.
    columns : list
        List of column names (or letters) in the Excel sheet to write to.
        Must match DataFrame columns by name.
    """
    from openpyxl import load_workbook
    
    wb = load_workbook(file_path)
    ws = wb[sheet_name]

    # Find column letters for named columns
    header_row = 1  # Assuming headers are in row 1
    col_mapping = {}
    
    for cell in ws[header_row]:
        if cell.value in columns:
            col_mapping[cell.value] = cell.column_letter

    # Write data to the appropriate columns
    for col in columns:
        if col not in data.columns:
            raise ValueError(f"Column '{col}' not found in DataFrame")
        
        if col not in col_mapping:
            raise ValueError(f"Column '{col}' not found in Excel sheet")
            
        col_letter = col_mapping[col]
        
        for i, value in enumerate(data[col], start=2):  # start=2 skips header row
            ws[f"{col_letter}{i}"] = value  # Fixed: now includes row number

    wb.save(file_path)

def write_results_to_csv(results: List[Dict[str, Any]], output_file: str, headers: List[str]) -> bool:
    """
    Write extraction results to a CSV file.
    
    Args:
        results: List of dictionaries containing extraction results
        output_file: Path to the output CSV file
        headers: List of column headers for the CSV
        
    Returns:
        Boolean indicating success or failure
    """
    if not results:
        print("No results were successfully extracted to write to CSV.")
        return False
        
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            # Use extrasaction='ignore' in case JSON has more fields than expected
            writer = csv.DictWriter(csvfile, fieldnames=headers, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(results)
        print(f"Successfully wrote {len(results)} results to {output_file}")
        return True
    except IOError as e:
        print(f"Error writing CSV file {output_file}: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred during CSV writing: {e}")
        return False
