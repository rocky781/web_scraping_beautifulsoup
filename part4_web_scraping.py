from bs4 import BeautifulSoup
import requests

# Try to fetch a webpage (may fail due to network restrictions)
# Using verify=False to bypass SSL verification for demo purposes
url = "https://example.com/"

print("=== FETCHING WEBPAGE ===")
try:
    result = requests.get(url, verify=False)
    
    # Check if request was successful
    print(f"Status code: {result.status_code}")
    print(f"Content length: {len(result.text)} characters")
    
    # Parse the HTML content
    doc = BeautifulSoup(result.text, "html.parser")
    
    # Print the title
    print("\n=== PAGE TITLE ===")
    print(doc.title)
    
    # Print the title string
    print("\n=== TITLE STRING ===")
    print(doc.title.string)
    
    # Find all headings
    print("\n=== ALL HEADINGS (h1, h2) ===")
    headings = doc.find_all(['h1', 'h2'])
    for h in headings:
        print(h)
    
    # Find all links
    print("\n=== ALL LINKS ===")
    links = doc.find_all('a')
    for link in links:
        print(f"Text: {link.string}, URL: {link.get('href')}")
    
    # Show first portion of prettified HTML
    print("\n=== PRETTIFIED HTML (first 1000 chars) ===")
    print(doc.prettify()[:1000])
    
except Exception as e:
    print(f"Network request failed: {e}")
    print("\n=== DEMONSTRATING WITH MOCK HTML ===")
    
    # Create mock HTML to demonstrate web scraping concepts
    mock_html = """
    <html>
    <body>
        <div class="product">
            <h1>RTX 3080 Graphics Card</h1>
            <span class="price-current">
                <strong>$2613</strong>
            </span>
        </div>
        <div class="product">
            <h1>RTX 3090 Graphics Card</h1>
            <span class="price-current">
                <strong>$3500</strong>
            </span>
        </div>
    </body>
    </html>
    """
    
    doc = BeautifulSoup(mock_html, "html.parser")
    print("Mock HTML parsed successfully!")
    print(doc.prettify())
