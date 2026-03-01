import requests
from bs4 import BeautifulSoup


def scrape_website(url: str):
    """
    Lightweight HTML scraper that works on Render.

    - Uses requests instead of Selenium/Chrome (no browser needed).
    - Returns raw HTML and no screenshot (frontend will simply not show one).
    """
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/123.0 Safari/537.36"
            )
        }
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
        html = resp.text
        # Screenshot generation is skipped on Render; return None.
        return html, None
    except Exception as e:
        raise Exception(f"Failed to fetch {url}: {e}")


def clean_body_content(body_content: str) -> str:
    soup = BeautifulSoup(body_content, "html.parser")
    for script_or_style in soup(["script", "style"]):
        script_or_style.extract()
    cleaned_content = soup.get_text(separator=" ")
    cleaned_content = "\n".join(
        line.strip() for line in cleaned_content.splitlines() if line.strip()
    )
    return cleaned_content
