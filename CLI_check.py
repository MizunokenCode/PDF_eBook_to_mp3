import getopt, sys
from constans import *

def CLI_check()-> tuple[str, str, str, str, str, str]: # outputs first the source than the output

    if len(sys.argv) < 2:
        print("""how to use the script: uv run 'main.py' 'path/to/input/pdf' 
        for info on flags read README.md""")
        sys.exit(1)
    
    argv = sys.argv[2:]
    options = "o:v:l:s:"
    long_options = ["output=", "voice=", "langues=", "search=", "skip="]
    source = sys.argv[1]
    output= OUTPUT_DIR
    voice= DEFAULT_VOICE
    language = DEFAULT_LANGUAGE
    search_word = SEARCH_WORD
    file_check = FILE_CHECK

    if not ".pdf" in source:
         print("the input file needs to me a .pdf file")
         sys.exit(1)
    
    
    try:
        augments ,values = getopt.getopt(argv, options, long_options) #augments is the option/value pair and values is what's a unkown option
        for cur_aug, cur_val in augments:
            print(cur_val,cur_aug)
            if cur_aug in ("-o", "--output"):
                output = cur_val
            elif cur_aug in ("-v", "--voice"):
                voice = cur_val
            elif cur_aug in ("-l", "--language"):
                language = cur_val
            elif cur_aug in ("-s", "--search"):
                 search_word = cur_val
            elif cur_aug in ("--skip"):
                file_check = cur_val
    except getopt.error as err:
        print(err)


    return source, output, voice, language, search_word, file_check
