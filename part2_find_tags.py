from bs4 import BeautifulSoup

# Read HTML from local file
with open("index.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")

# Find tags by name - access first tag with that name
print("=== FINDING TAGS BY NAME ===")
tag = doc.title
print("First title tag:", tag)

# Get the string inside the tag
print("\n=== ACCESSING TAG STRING ===")
print("Title string:", tag.string)

# Modify the tag
tag.string = "Hello World"
print("\n=== AFTER MODIFICATION ===")
print("Modified title:", tag)

# Show the entire document to see the change
print("\n=== ENTIRE DOCUMENT (title changed) ===")
print(doc.title)

# Find the first link (a tag)
print("\n=== FIRST LINK ===")
link = doc.a
print(link)

# Find ALL links (a tags)
print("\n=== ALL LINKS ===")
all_links = doc.find_all("a")
for a in all_links:
    print(a)

# Find ALL paragraph tags
print("\n=== ALL PARAGRAPHS ===")
all_paragraphs = doc.find_all("p")
for p in all_paragraphs:
    print(p)
