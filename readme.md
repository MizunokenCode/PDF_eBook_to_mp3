creating mp3 audio from PDF-files using Supertonc3 from Huggingface


you need uv pakage manager and python 3.11
the libarys: Pydub and PyPDF2 
and you need to install supertonic https://github.com/supertone-oss-archive/supertonic from Hugging face in the directory

Flags:

"-o" / "--output=" = defines the output directory

"-v" / "--voice=" = wich voice style to use

"-l" / "--langues=" = wich langues the tts will use to read

"-s" /"--search=" = the word that changes from one chapter to another

to use open the text_to_mp3 directory in VsCode and check if the virtual enviroment is aktive.
type "python main.py input/dir/file output/dir" in the CLI
if no output is given the directory results/ in the project root will be used (it wont be generated on its own)
