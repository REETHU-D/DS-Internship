# BeautifulSoup Web Sourcing

## Project Description
This project extracts structural HTML tables from public websites using Python and BeautifulSoup.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- CSV

## Features
- Fetches HTML content from public websites.
- Parses HTML using BeautifulSoup.
- Identifies structural HTML tables.
- Extracts table headers and rows.
- Saves extracted data into a CSV file.
- Uses reusable Python functions.
- Handles HTTP request errors.

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python scraper.py
```

## Output

The extracted table data is saved in:

`scraped_data.csv`

## Project Files
- `scraper.py` – Main scraping program.
- `requirements.txt` – Required Python libraries.
- `scraped_data.csv` – Extracted table data.
- `README.md` – Project documentation.