
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import re

URL = "https://agritech.tnau.ac.in/expert_system/paddy/Schemes.html"

OUTPUT_FILE = Path("data/tn_agri_schemes.md")


def scrape_website():

    print("Fetching TNAU website...")

    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    # Remove unwanted HTML elements
    for tag in soup([
        "script",
        "style",
        "nav",
        "footer",
        "header"
    ]):
        tag.decompose()

    # Extract text once instead of separately processing
    # paragraphs, lists and tables.
    raw_text = soup.get_text(separator="\n", strip=True)

    # Clean individual lines
    lines = []

    for line in raw_text.splitlines():

        line = re.sub(r"\s+", " ", line).strip()

        if not line:
            continue

        # Remove common navigation labels
        if line.upper() in [
            "HOME",
            "ABOUT US",
            "CONTACT US",
            "TOP"
        ]:
            continue

        lines.append(line)

    # Remove consecutive duplicate lines
    cleaned_lines = []

    for line in lines:
        if not cleaned_lines or cleaned_lines[-1] != line:
            cleaned_lines.append(line)

    # Build Markdown output
    markdown = "\n".join(cleaned_lines)

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_text(
        markdown,
        encoding="utf-8"
    )

    print("\nScraping completed!")
    print("Output:", OUTPUT_FILE)
    print("Total lines:", len(cleaned_lines))
    print("Total characters:", len(markdown))


if __name__ == "__main__":
    scrape_website()
