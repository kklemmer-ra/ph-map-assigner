import os

# --- Configuration ---
# WARNING: Storing API keys directly in code is insecure. Use environment variables or secrets management.
# Better approach would be to use: api_key = os.environ.get('OPENAI_API_KEY')
api_key = os.environ.get('OPENAI_API_KEY')

INPUT_FILE = "/Users/kklemmer/Documents/aws_bulk_upload_test.xlsx"  # Input Excel file with company data
EXCEL_FILE = INPUT_FILE
SAVE_EXCEL = True  # Whether to save results back to the Excel file
MAP_NAMES_CSV = "/Users/kklemmer/Documents/python/tools/triage/ph-map-assigner/data/map_names.csv"  
