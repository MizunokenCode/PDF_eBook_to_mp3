# Discription
This is a Tool that uses the TTS system Supertonic 3 from Hugging face to create .mp3 files from an PDF eBook as imput and split each chapter into a .mp3 file. using Python.
This Tool works best with PDF Files that are formatted like this:

Chap. (Number of the Chapter)

Chapter name

content of the chapter

and so on.

## installation 
1. create a Python 3.11.18 venv with the uv package manager. If you dont have uv installed follow https://docs.astral.sh/uv/getting-started/installation/
2. Install Supertonic 3 look at https://huggingface.co/Supertone/supertonic-3 for help with that. on the first run you need to set the variable in **synthesize.py line. 12 auto_download to True** to Download the models when running the tool for the first time
3. you need the Python Library: pathllib, pydub, PyPDF2, nltk 
5. for Pydub you also need to install FFMpeg you can use Webi https://webinstall.dev/ffmpeg/ for that, or follow the offical page https://ffmpeg.org/download.html
6. for nltk you need to remove the `#` in file **tts.py line 11** to download the sent tokenizer

## how to use
1. first you enter the Virtual Environment(venv) of the project
2. then you type `uv run main.py Path/to/input/file.pdf` in the CLI, after the input file you can use the Flags to customize the output
3. when you get the error of unsupported Symbols add the Symbol to the **unsupported** list in **list_of_unsupportet_characters.py** if you want to replace the meaning of an unsupported symbole add a tuple like this *(symbole, words that replace the symbole)* to the **to_replace** list
4. when you want to change the Default values go to **constans.py**

## Flags

"-o" / "--output=" = defines the output directory, default is "results/" in the project root

"-v" / "--voice=" = wich voice style to use, default is set to M1

"-l" / "--langues=" = wich langues the tts will use to read, deafault is English.
For a list of supported Langues and there codes look at https://huggingface.co/Supertone/supertonic-3#supported-languages

"-s" /" --search=" = the word that changes from one chapter to another. Default is "Chap"

"--skip=" = skips a Chapter if a file with the same name already exists Default is "True"


[![Boot.dev First Personal Project certificate](https://api.boot.dev/v1/static/certificate/dc6adc19-16f4-48d0-9e97-06056b3e6750)](https://www.boot.dev/certificates/dc6adc19-16f4-48d0-9e97-06056b3e6750)
