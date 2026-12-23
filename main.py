import sys
from tts import tts
from CLI_check import CLI_check




def main():
    source , output = CLI_check()

    tts(source,output)

if __name__ == "__main__":
    main()
    sys.exit(0)