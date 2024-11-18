from bs4 import BeautifulSoup

# Read HTML from local file
with open("index.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")

# Print the document (raw)
print("=== RAW HTML ===")
print(doc)

# Print the document (formatted/prettified)
print("\n=== PRETTIFIED HTML ===")
print(doc.prettify())
