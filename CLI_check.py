import sys
from constans import *

def CLI_check()-> tuple: # outputs first the source than the output
    
    if len(sys.argv) < 2:
        print("""how to use the script: uv run 'main.py' 'path/to/input/pdf' 'path/to/output_dir/' '"voice_style"' 'language' ,
        only the input path is mandetory
        output deafault is 'result' in the project root voice_style default is "F4" and default Langues is "en" """)
        sys.exit(1)

    elif len(sys.argv) >= 5:
        source = sys.argv[1]
        output = sys.argv[2]
        voice = sys.argv[3]
        language = sys.argv[4]

    elif len(sys.argv) == 4:
        source = sys.argv[1]
        output = sys.argv[2]
        voice = sys.argv[3]
        language = DEFAULT_LANGUAGE

    elif len(sys.argv) == 3:
        source = sys.argv[1]
        output = sys.argv[2]
        voice = DEFAULT_VOICE
        language = DEFAULT_LANGUAGE
    
    else:
        source = sys.argv[1]
        output = OUTPUT_DIR
        voice = DEFAULT_VOICE
        language = DEFAULT_LANGUAGE
    
    return source, output, voice, language