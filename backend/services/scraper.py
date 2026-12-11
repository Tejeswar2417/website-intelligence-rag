
import httpx
from bs4 import BeautifulSoup


def scrape_website(url: str):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = httpx.get(
            url,
            headers=headers,
            timeout=20,
            follow_redirects=True
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary elements
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        title = soup.title.string.strip() if soup.title and soup.title.string else "No Title"

        text = soup.get_text(separator=" ", strip=True)

        return {
            "url": str(response.url),
            "title": title,
            "content": text,
            "status": "success"
        }

    except httpx.HTTPError as error:
        return {
            "url": url,
            "status": "error",
            "message": str(error)
        }
