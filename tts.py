from pydub import AudioSegment
from supertonic import TTS
from text import get_text
import os



def tts(source:str,output_dir :str, voice :str, language :str)-> None: #creating .wav files and converting them to .mp3
    dict= get_text (source)
    
    for key in dict:
        title_wav = key + ".wav"
        title_mp3 = key + ".mp3"
        
        # Download the archived model to assets/ first; see the main README.
        model_dir = "assets"
        tts = TTS(model="supertonic-3", model_dir=model_dir, auto_download=False)
        
 
        # Get a voice style
        style = tts.get_voice_style(voice_name=voice) #M4

        # Generate speech
        wav, duration = tts.synthesize(dict[key], lang=language, voice_style=style, verbose= True)
        # wav: np.ndarray, shape = (1, num_samples)
        # duration: np.ndarray, shape = (1,)

        # Save to file
        tts.save_audio(wav,f"{output_dir}/{title_wav}")
        print(f"Generated {duration[0]:.2f}s of audio") 
        
        # convert the .wav file to an .mp3 file and deleting the .wav file
        AudioSegment.from_wav(f"{output_dir}/{title_wav}").export(f"{output_dir}/{title_mp3}", format="mp3")
        os.remove(f"{output_dir}/{title_wav}") # delete the file completle
        print(f"converted {title_wav} in {title_mp3} and deleted {title_wav}")