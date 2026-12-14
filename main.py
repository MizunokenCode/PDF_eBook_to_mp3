import sys
from pydub import AudioSegment
from supertonic import TTS
from PyPDF2 import PdfReader
from text import get_text
import os
#from send2trash import send2trash



def tts(source:str,output_dir:str)-> None:
    dict= get_text (source)
    
    for key in dict:
        title_wav = key + ".wav"
        title_mp3 = key + ".mp3"
        
        # Download the archived model to assets/ first; see the main README.
        model_dir = "assets"
        tts = TTS(model="supertonic-3", model_dir=model_dir, auto_download=False)
        
 
        # Get a voice style
        style = tts.get_voice_style(voice_name="F4") #M4

        # Generate speech
        wav, duration = tts.synthesize(dict[key], lang="en", voice_style=style, verbose= True)
        # wav: np.ndarray, shape = (1, num_samples)
        # duration: np.ndarray, shape = (1,)

        # Save to file
        #output_dir.mkdir(exist_ok=True)
        tts.save_audio(wav,f"{output_dir}/{title_wav}")
        print(f"Generated {duration[0]:.2f}s of audio") 
        
        # convert the .wav file to an .mp3 file and deleting (Send2Trash) the .wav file
        AudioSegment.from_wav(f"{output_dir}/{title_wav}").export(f"{output_dir}/{title_mp3}", format="mp3")
        os.remove(f"{output_dir}/{title_wav}") # delete the file completle
        #send2trash(f"{output_dir}/{title_wav}") # moves the file to the trash bin 

def CLI_check()-> tuple[str:str]: # outputs first the source than the output
    
    if len(sys.argv) < 2:
        print("how to use the scrip: python 'main.py' 'path/to/input/pdf' 'path/to/output_dir/' output deafault is 'result' in the project root")
        sys.exit(1)

    elif len(sys.argv) >= 3:
        output = sys.argv[2]
        source =sys.argv[1]

    else:
        source=sys.argv[1]
        output= "results"
    return source, output

def main():
    source , output = CLI_check()

    tts(source,output)

main()
sys.exit(0)