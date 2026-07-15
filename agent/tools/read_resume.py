from pypdf import PdfReader
from pathlib import Path


def read_resume(fileName):
    extractName = fileName["resume_name"]
    fullPath = Path("./resumes") / extractName
    print("The full path is " + str(fullPath) + "\n")
    reader = PdfReader(fullPath)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text



