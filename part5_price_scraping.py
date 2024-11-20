"""
Price Scraping - Find prices on a webpage using BeautifulSoup
Key concept: Find text like "$" and navigate to parent element to get full price
"""

from bs4 import BeautifulSoup
import requests

# Create mock HTML that simulates a product page with prices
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
    <div class="product">
        <h1>AMD Ryzen 5900X</h1>
        <span class="price-current">
            <strong>$549</strong>
        </span>
    </div>
</body>
</html>
"""

print("=== PARSING MOCK HTML ===")
doc = BeautifulSoup(mock_html, "html.parser")

# Find all dollar signs in the document (using string instead of deprecated text)
print("\n=== FINDING ALL '$' SYMBOLS ===")
prices = doc.find_all(string="$")
print(f"Found {len(prices)} dollar signs")
for p in prices:
    print(f"  Dollar sign: {repr(p)}")

# Navigate to parent element to get full price
print("\n=== USING .parent TO GET FULL PRICE ===")
for price in prices:
    parent = price.parent
    print(f"Dollar sign's parent: {parent}")
    
    # Find the strong tag inside the parent
    strong = parent.find("strong")
    if strong:
        print(f"  Price: {strong.string}")

# Alternative: Find all strong tags directly
print("\n=== ALTERNATIVE: FIND ALL STRONG TAGS ===")
all_strong = doc.find_all("strong")
for strong in all_strong:
    print(f"  Price found: {strong.string}")

# Full example: Extract product names with prices
print("\n=== FULL EXAMPLE: PRODUCTS WITH PRICES ===")
products = doc.find_all("div", class_="product")
for product in products:
    name = product.find("h1").string
    price = product.find("strong").string
    print(f"Product: {name}, Price: {price}")
