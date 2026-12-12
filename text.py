from PyPDF2 import PdfReader

#reader = PdfReader("py/input/Jack of all trades.pdf")
#page = reader.pages[0]
#print(len(reader.pages))
#print(page.extract_text())


def get_text(path,):
    content = ""
    reader =PdfReader(path)
    number = len(reader.pages)
    for i in range(0,number):
        page = reader.pages[i]
        content = content + page.extract_text()

    split_by_line = content.splitlines()
    
    chapters ={}
    chap_line = ""
    for line in split_by_line:
        if "Chapter" in line:
            chap_line = line
            chapters[chap_line] = line
        elif "□" in line:
            chapters.update({chap_line:chapters[chap_line]+" "})
        else:
            chapters.update({chap_line:chapters[chap_line]+" "+ line})

    return chapters