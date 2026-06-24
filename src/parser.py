from PyPDF2 import PdfReader
 
def extract_text_from_pdf(pdf_file):
    reader= PdfReader(pdf_file)
    #Pdfreader obj for pdf_file ready
    #now take an empyt text and add the extracted text
    #page by page
    text=""
    for page in reader.pages:
        text+= page.extract_text()
    return text
