# Deck Parser

A tool for extracting structured information from business pitch decks using OpenAI's assistants API.

## Overview

This application processes business documents (pitch decks) and extracts key information such as:
- Company name and website
- Industry and sub-industry
- Problem statements and solutions
- Target market details
- Financial information (revenue, margins)
- Team information
- Funding details

The extracted information is consolidated into a CSV file for further analysis.

## Project Structure

```
deck_parser/
│
├── config.py                 # Configuration variables and settings
├── main.py                   # Main execution script
│
├── utils/
│   ├── __init__.py           # Makes utils a package
│   ├── file_utils.py         # File handling utilities
│   ├── openai_utils.py       # OpenAI API interaction utilities
│   ├── prompts.py            # System and user prompts
│   └── logging_utils.py      # Enhanced logging functionality
│
├── data/                     # Input directory for documents to process
│   └── README.md             # Instructions for input files
│
└── requirements.txt          # Project dependencies
```

## Setup and Installation

1. Clone this repository
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Update the API key in `config.py` (preferably using environment variables)
4. Place pitch deck documents in the `data/` directory

## Usage

Run the application with:

```
python main.py
```

The script will:
1. Find all supported files in the `data/` directory
2. Create an OpenAI assistant with file search capabilities
3. Process each file individually
4. Extract structured information using the OpenAI API
5. Consolidate results into `deck_extractions_isolated.csv`

## Configuration

You can modify the following in `config.py`:
- OpenAI API key
- Assistant name and model
- Input and output file paths
- Supported file extensions
- Extraction fields list

## Dependencies

- OpenAI Python SDK (v1.18.0+)

## License

[Add your license information here]
