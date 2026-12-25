from pydub import AudioSegment
from supertonic import TTS
from text import get_text
#import os
import numpy as np



def tts(source:str,output_dir :str, voice :str, language :str, search_word :str)-> None: #creating .wav files and converting them to .mp3
    dict= get_text (source, search_word)
    
    for key in dict:
        title_wav = key + ".wav"
        title_mp3 = key + ".mp3"
        
        # Download the archived model to assets
        model_dir = "assets"
        tts = TTS(model="supertonic-3", model_dir=model_dir, auto_download=False)
        
 
        # Get a voice style
        style = tts.get_voice_style(voice_name=voice) 

        # Generate speech
        wav, duration = tts.synthesize(dict[key], lang=language, voice_style=style, verbose= True)
        # wav: np.ndarray, shape = (1, num_samples)
        # duration: np.ndarray, shape = (1,)

        # Save to file
        
        pcm_data = (np.clip(wav, -1.0, 1.0) * 32767).astype(np.int16)
        # converts the sound array into 16bit (range -32,768 to 32,767) so pydub can use it
        # and filters spike higher or lower tha 1, -1 
        # .astype(np.int16) drops any additional decimal points to convert the array into 16bit

        audio_segment = AudioSegment(
            pcm_data.tobytes(), # converts pcm_data into raw bytes pydub can use
            frame_rate = 44100, #defines the sample rate (speed)
            sample_width= 2, # tells pydub how many bytes each sample takes in memory 2bytes = 16bits
            channels = 1 # how many channels 1 is mono audio
        )
        audio_segment.export(f"{output_dir}/{title_mp3}",format="mp3", bitrate="192k")
        #exports aduio_segment in the path with the name as mp3 formart abd 1*2k bitrate
        
        
        #tts.save_audio(wav,f"{output_dir}/{title_wav}")
        print(f"Generated {duration[0]:.2f}s of audio") 
        
        
        # convert the .wav file to an .mp3 file and deleting the .wav file
        
        #AudioSegment.from_wav(f"{output_dir}/{title_wav}").export(f"{output_dir}/{title_mp3}", format="mp3")
        #os.remove(f"{output_dir}/{title_wav}") # delete the file completle
        #print(f"converted {title_wav} in {title_mp3} and deleted {title_wav}")