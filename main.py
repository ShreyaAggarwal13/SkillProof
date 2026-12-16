import pdfplumber
def extract_text(path):
    full_text= ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            if(page.extract_text() != None):
                full_text += page.extract_text()
        return full_text
                
text = extract_text("EmaaResume.pdf")
with pdfplumber.open("EmaaResume.pdf") as pdf:
    page = pdf.pages[0]
    header = page.crop((0, 0, page.width, page.height*0.17))
    left = page.crop((0, page.height*0.17, page.width*0.64, page.height))
    right = page.crop((page.width*0.64, page.height*0.17, page.width, page.height))
    print(header.extract_text())
    print(left.extract_text())
    print(right.extract_text())