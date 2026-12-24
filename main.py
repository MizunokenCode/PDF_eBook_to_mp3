import sys
from tts import tts
from CLI_check import CLI_check
from text import get_text




def main():
    source, output, voice, language = CLI_check()



    tts(source,output, voice, language)

if __name__ == "__main__":
    main()
    sys.exit(0)