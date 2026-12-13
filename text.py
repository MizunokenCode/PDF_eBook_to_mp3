from PyPDF2 import PdfReader

#reader = PdfReader("py/input/Jack of all trades.pdf")
#page = reader.pages[0]
#print(len(reader.pages))
#print(page.extract_text())


def get_text(path,):
    content = ""
    reader =PdfReader(path)
    num_pages = len(reader.pages)
    for i in range(0,num_pages):
        page = reader.pages[i]
        content = content + page.extract_text() + "\n"

    split_by_line:list = content.splitlines()
    
    chapters ={}
    chap_line = ""
    for line in split_by_line:
        if "Chapter" in line:
            chap_line = line
            chapters[chap_line] = line
        elif "□" in line:
            chapters.update({chap_line:chapters[chap_line]+ "\n"})
        else:
            chapters.update({chap_line:chapters[chap_line]+ "\n" + line})

    return chapters

#print(get_text("input/Jack of all trades.pdf"))