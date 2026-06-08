import re
import requests
from bs4 import BeautifulSoup

WCAG_URL = "https://www.w3.org/TR/WCAG22/"

def extract_sections():
    res = requests.get(WCAG_URL)
    soup = BeautifulSoup(res.text, "html.parser")

    sections = []

    for h in soup.find_all(["h2", "h3", "h4"]):

        text = h.get_text(" ", strip=True)
        match = re.match(r"^(\d+\.\d+\.\d+)\s+(.*)", text)

        if match:
            wcag_id = match.group(1)
            title = match.group(2)

            body = []
            for sib in h.find_next_siblings():
                if sib.name and sib.name.startswith("h"):
                    break
                body.append(sib.get_text(" ", strip=True))

            sections.append({
                "wcag_id": wcag_id,
                "title": title,
                "text": " ".join(body),
                "url": WCAG_URL + "#" + wcag_id
            })

    return sections