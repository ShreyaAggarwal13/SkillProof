import pdfplumber
def extract_text(path):
    full_text= ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            if(page.extract_text() != None):
                full_text += page.extract_text()
        return full_text
                
text = extract_text("Shreya_Aggarwal_Resume.pdf")
print(text)
