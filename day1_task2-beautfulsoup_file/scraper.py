
import requests
import csv
from bs4 import BeautifulSoup


def get_html(url):
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()
    return response.text


def extract_table(html):
    soup = BeautifulSoup(html, "html.parser")

    table = soup.find("table", class_="wikitable")

    if table is None:
        raise ValueError("No table found!")

    headers = [
        th.get_text(" ", strip=True)
        for th in table.find_all("th")
    ]

    data = []

    for row in table.find_all("tr")[1:]:
        cells = [
            cell.get_text(" ", strip=True)
            for cell in row.find_all(["td", "th"])
        ]

        if len(cells) == len(headers):
            data.append(cells)

    return headers, data


def save_csv(headers, data, filename):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(data)


def main():
    url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

    html = get_html(url)

    headers, data = extract_table(html)

    save_csv(headers, data, "scraped_data.csv")

    print("Records extracted:", len(data))
    print("CSV saved successfully!")


if __name__ == "__main__":
    main()
