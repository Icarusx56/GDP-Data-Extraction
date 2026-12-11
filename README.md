# Largest Economies 2023

Scrapes the top 10 economies by nominal GDP from an archived Wikipedia snapshot (September 2023) and saves the cleaned result as a CSV file.

## What it does

1. Reads the tables from the archived Wikipedia page with `pandas.read_html`
2. Selects the country and GDP columns from the main table
3. Keeps the top 10 rows
4. Converts GDP from millions to billions of US dollars and rounds to two decimals
5. Exports the result to `Largest_economies2023.csv`

## Requirements

- Python 3.8+
- pandas
- numpy
- lxml

```bash
pip install pandas numpy lxml
```

## Usage

```bash
python main.py
```

This prints the table and writes `Largest_economies2023.csv` to the working directory.

## Output

| Column | Description |
|---|---|
| Country | Country name |
| GDP (Billion USD) | Nominal GDP in billions of US dollars |

## Data source

[List of countries by GDP (nominal)](https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29),
