import sys
from tts import tts
from CLI_check import CLI_check
from text import get_text
from pathlib import Path
from constans import * 




def main():
    source, output, voice, language = CLI_check()
    Path(output).mkdir(parents=True, exist_ok=True)

    print("created directory")
    tts(source,output, voice, language)

if __name__ == "__main__":
    main()
    sys.exit(0)