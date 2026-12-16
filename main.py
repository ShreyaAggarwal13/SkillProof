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
    left = page((0,0 , page.width/2, page.height))
    print(left.extract_text)