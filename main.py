"""
Main execution script for the Deck Parser.

This script:
1. Finds files to process based on allowed extensions
2. Creates an OpenAI assistant with file search capabilities
3. Processes each file individually
4. Extracts structured information from each file
5. Consolidates results into a CSV
"""

import os
import time
import json
import traceback
from openai import OpenAI
import pandas as pd

# Import configuration
from config import (
    api_key, INPUT_FILE, EXCEL_FILE, SAVE_EXCEL, MAP_NAMES_CSV
)

# Import utilities
from utils import (
    # bs4 utils
    scrape_company_info,
    get_map_names,
    classify_company, 
    read_excel_columns,
    write_columns_to_excel
)


def main():
    """Main function to process companies and classify them."""
    
    df = read_excel_columns(INPUT_FILE)
    client = OpenAI(api_key=api_key)

    # Initialize results list
    results = []
    
    # Load data
    companies = df  # pd.read_csv("aws_companies.csv")
    map_names = get_map_names(MAP_NAMES_CSV)
    
    print(f"Processing {len(companies)} companies...")
    
    # Loop over companies
    for idx, company in enumerate(companies.itertuples(), 1):
        print(f"Processing {idx}/{len(companies)}: {company.name}")
        
        try:
            # Scrape company information
            title, description = scrape_company_info("https://" + company.url)
            print(f"\tDescription: {description[:100]}..." if len(description) > 100 else description)
            
            # Classify the company
            answer = classify_company(client, company.name, description, map_names)
            json_object = json.loads(answer)
            
            # Save results
            results.append({
                "Company": company.name,
                "URL": company.url,
                "Description": description,
                "Map": json_object.get("map_name", "N/A"),
                "Vertical": json_object.get("vertical", "N/A"),
                "Impact Mechanism": json_object.get("impact_mechanism", "N/A")
            })
            
        except Exception as e:
            print(f"Error processing {company.name}: {str(e)}")
            # Add error result
            results.append({
                "Company": company.name,
                "URL": company.url,
                "Description": f"Error: {str(e)}",
                "Map": "N/A",
                "Vertical": "N/A",
                "Impact Mechanism": "N/A"
            })
    
    # Convert results to DataFrame
    df_out = pd.DataFrame(results)
    
    # Save to CSV
    csv_output_path = "map_assignments.csv"
    df_out.to_csv(csv_output_path, index=False)
    print(f"✅ Results saved to {csv_output_path}")
    
    if SAVE_EXCEL:
        write_columns_to_excel(EXCEL_FILE, df_out, sheet_name="Sheet1", columns=["Map", "Vertical", "Impact Mechanism"])
    
    return df_out

if __name__ == "__main__":
    # You'll need to define/import these variables:
    # - df: your companies DataFrame
    # - client: your classification client
    # - scrape_company_info: function to scrape company info
    # - classify_company: function to classify companies
    # - get_map_names: function to get map names
    
    result_df = main()
    print(f"Processing complete! Classified {len(result_df)} companies.")