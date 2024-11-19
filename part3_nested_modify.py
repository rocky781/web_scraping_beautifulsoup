from bs4 import BeautifulSoup

# Read HTML from local file
with open("index.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")

# Find nested tags - find all paragraphs, then find bold tags inside
print("=== FINDING NESTED TAGS ===")
tags = doc.find_all("p")
print(f"Found {len(tags)} paragraph tags")

# For each paragraph, find bold tags inside
for i, tag in enumerate(tags):
    bold_tags = tag.find_all("b")
    if bold_tags:
        print(f"Paragraph {i} has {len(bold_tags)} bold tags")
        for b in bold_tags:
            print(f"  - {b}")

# Also show nested italic tags
print("\n=== FINDING ITALIC TAGS ===")
all_italic = doc.find_all("i")
for i in all_italic:
    print(i)

# MODIFY HTML - Change placeholder of input tags
# First let's see what input tags exist
print("\n=== MODIFYING HTML ===")
# For this example, let's modify all bold tags to say something different
# Let's add a new attribute or change text

# Create a simple HTML to modify
simple_html = """
<html>
<body>
<input type="text" placeholder="Enter name">
<input type="text" placeholder="Enter email">
</body>
</html>
"""

soup = BeautifulSoup(simple_html, "html.parser")

# Find all input tags
inputs = soup.find_all("input", type="text")
print(f"Found {len(inputs)} input tags")

# Modify each input's placeholder
for tag in inputs:
    tag['placeholder'] = "I changed you!"
    print(f"Modified: {tag}")

# Save the modified HTML to a file
print("\n=== SAVING MODIFIED HTML ===")
with open("modified.html", "w") as file:
    file.write(str(soup))

print("Saved to modified.html")
