from PyPDF2 import PdfReader
from unsupported_check import check

#reader = PdfReader("py/input/Jack of all trades.pdf")
#page = reader.pages[0]
#print(len(reader.pages))
#print(page.extract_text())


def get_text(path, search_word) -> dict[str:str]:
    content = ""
    reader =PdfReader(path)
    num_pages = len(reader.pages)
    for i in range(0,num_pages):
        content += reader.pages[i].extract_text() + "\n"

    
    
    split_by_line:list = content.splitlines()
    
    list_of_lines = check(split_by_line)
    del split_by_line


    chapters ={}
    chap_name = f"{search_word} 0"
    content = ""

    for line in range(0, len(list_of_lines)):
        
        if search_word in list_of_lines[line]:
            chap_name = list_of_lines[line]
            content += list_of_lines[line] + "\n "

        elif search_word in list_of_lines[line -1]:
            content += list_of_lines[line] + "\n " +"\n "
        
        elif line + 1 == len(list_of_lines):
            content += list_of_lines[line]
            chapters[chap_name] = content

        elif search_word in list_of_lines[line +1]:
            content += list_of_lines[line] + "\n "
            chapters[chap_name] = content
            content = ""
        
        elif "" == list_of_lines[line]:
            continue
        
        else:
            content += list_of_lines[line] + "\n "

    return chapters
