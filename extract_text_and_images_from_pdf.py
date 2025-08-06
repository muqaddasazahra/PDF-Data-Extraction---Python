from pypdf import PdfReader

reader = PdfReader("OOP_10122018.pdf")

# Print the number of pages in the PDF
print(f"There are {len(reader.pages)} Pages")

# Get the first page (index 0) 
page = reader.pages[0]
# Use extract_text() to get the text of the page
print(page.extract_text())

# Go through every page and get the text and images
for i in range(len(reader.pages)):
  page = reader.pages[i]
  for img in page.images:
        with open(img.name, "wb") as fp:
                fp.write(img.data)
  
  with open(f"page{i+1}", "w" ,encoding="utf-8") as p:
    p.write(page.extract_text())
   