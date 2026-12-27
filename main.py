import sys
from tts import tts
from CLI_check import CLI_check
from text import get_text
from pathlib import Path




def main():
    source, output, voice, language, search_word, file_check = CLI_check()
    Path(output).mkdir(parents=True, exist_ok=True)

    tts(source,output, voice, language, search_word, file_check)

if __name__ == "__main__":
    main()
    sys.exit(0)