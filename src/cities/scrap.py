import csv
import requests
from bs4 import BeautifulSoup

URL = "https://de.wikipedia.org/wiki/Liste_der_St%C3%A4dte_in_%C3%96sterreich"
OUTPUT_FILE = "staedte_oesterreich.csv"

RAW_COLS = ["Stadt", "Bezirk", "Bundesland", "Marktseit", "Stadtseit", "VZ2001", "RZ2011", "POPREG2025"]
OUTPUT_COLS = ["Stadt", "Bezirk", "Bundesland", "Markt seit", "Stadt seit", "VZ 2001", "RZ 2011", "POPREG 2025"]

HTTP_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    )
}


def fetch_page(url: str) -> BeautifulSoup:
    """Lädt eine Webseite und gibt ein BeautifulSoup-Objekt zurück."""
    response = requests.get(url, headers=HTTP_HEADERS, timeout=30)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def find_target_table(soup: BeautifulSoup, columns: list[str]) -> tuple:
    """Findet die Tabelle mit den erwarteten Spalten.

    Returns:
        Tuple aus (table, header_row, col_indices)
    """
    for table in soup.find_all("table"):
        for row in table.find_all("tr"):
            cells = row.find_all(["th", "td"])
            texts = [c.get_text(strip=True) for c in cells]
            if all(col in texts for col in columns):
                col_indices = [texts.index(col) for col in columns]
                return table, row, col_indices
    raise ValueError("Keine Tabelle mit den erwarteten Spalten gefunden.")


def extract_table_data(table, header_row, col_indices: list[int]) -> list[list[str]]:
    """Extrahiert die Daten aus der Tabelle ab der Header-Zeile."""
    all_rows = table.find_all("tr")
    header_idx = all_rows.index(header_row)
    header_texts = [c.get_text(strip=True) for c in header_row.find_all(["th", "td"])]

    data = []
    for row in all_rows[header_idx + 1:]:
        cells = row.find_all(["td", "th"])
        if not cells:
            continue
        row_data = [cells[i].get_text(strip=True) if i < len(cells) else "" for i in col_indices]
        if row_data == header_texts[:len(col_indices)]:
            continue
        data.append(row_data)
    return data


def write_csv(data: list[list[str]], output_file: str, columns: list[str]) -> None:
    """Schreibt die Daten in eine CSV-Datei mit BOM für Excel-Kompatibilität."""
    with open(output_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)


def main():
    soup = fetch_page(URL)
    table, header_row, col_indices = find_target_table(soup, RAW_COLS)
    data = extract_table_data(table, header_row, col_indices)
    write_csv(data, OUTPUT_FILE, OUTPUT_COLS)
    print(f"{len(data)} Zeilen in '{OUTPUT_FILE}' geschrieben.")


if __name__ == "__main__":
    main()
