from crewai.tools import tool
from crewai_tools import SerperDevTool
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time

# @tool
# def count_letters(sentence: str) -> int:
#     """
#     Count the amount of letters in a sentence.

#     Parameters:
#         sentence: The sentence to count the letters of.

#     Returns:
#         The number of letters in the sentence.
#     """
#     print(f"tool called with sentence: {sentence}")
#     return len(sentence)

search_tool = SerperDevTool(n_search=30)


@tool
def scrape_tool(url: str) -> str:
    """
    Scrape the content of a web page. If the page is not found, return "No content".

    Parameters:
        url: The URL of the web page to scrape.

    Returns:
        The content of the web page.
    """
    print(f"Scraping URL: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        time.sleep(1)
        html = page.content()
        browser.close()

    soup = BeautifulSoup(html, "html.parser")

    unwanted_tags = [
        "header",
        "footer",
        "nav",
        "aside",
        "script",
        "style",
        "noscript",
        "iframe",
        "form",
        "button",
        "input",
        "select",
        "textarea",
        "img",
        "svg",
        "canvas",
        "audio",
        "video",
        "embed",
        "object",
    ]

    for tag in soup.find_all(unwanted_tags):
        tag.decompose()

    content = soup.get_text()

    return content if content != "" else "No content"
