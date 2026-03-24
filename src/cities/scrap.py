import csv
import requests
from bs4 import BeautifulSoup

URL = "https://de.wikipedia.org/wiki/Liste_der_St%C3%A4dte_in_%C3%96sterreich"
OUTPUT_FILE = "staedte_oesterreich.csv"

# Raw header texts as they appear in the HTML (no spaces)
RAW_COLS = ["Stadt", "Bezirk", "Bundesland", "Marktseit", "Stadtseit", "VZ2001", "RZ2011", "POPREG2025"]
# Column names for the output CSV
OUTPUT_COLS = ["Stadt", "Bezirk", "Bundesland", "Markt seit", "Stadt seit", "VZ 2001", "RZ 2011", "POPREG 2025"]

http_headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    )
}

response = requests.get(URL, headers=http_headers, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Find the table whose header row contains exactly the expected columns
target_table = None
header_row = None
col_indices = []

for table in soup.find_all("table"):
    for row in table.find_all("tr"):
        cells = row.find_all(["th", "td"])
        texts = [c.get_text(strip=True) for c in cells]
        if all(col in texts for col in RAW_COLS):
            target_table = table
            header_row = row
            col_indices = [texts.index(col) for col in RAW_COLS]
            break
    if target_table:
        break

if target_table is None:
    raise ValueError("Keine Tabelle mit den erwarteten Spalten gefunden.")

all_rows = target_table.find_all("tr")
header_row_idx = all_rows.index(header_row)

data = []
for row in all_rows[header_row_idx + 1:]:
    cells = row.find_all(["td", "th"])
    if not cells:
        continue
    row_data = [cells[i].get_text(strip=True) if i < len(cells) else "" for i in col_indices]
    # Skip repeated header rows
    if row_data == [c.get_text(strip=True) for c in header_row.find_all(["th", "td"])[:len(col_indices)]]:
        continue
    data.append(row_data)

# utf-8-sig adds the BOM so the file opens correctly in Excel
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(OUTPUT_COLS)
    writer.writerows(data)

print(f"{len(data)} Zeilen in '{OUTPUT_FILE}' geschrieben.")