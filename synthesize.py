from supertonic import TTS
from pydub import AudioSegment
import numpy as np  
from Trim_Trailing_silence import trim_trailing_silence



def synthesize(text, language, voice):

    # Download the archived model to assets
    model_dir = "assets"
    tts = TTS(model="supertonic-3", model_dir=model_dir, auto_download=False)
 
    # Get a voice style
    style = tts.get_voice_style(voice_name=voice) 



    # Generate speech
    wav, duration = tts.synthesize(text, lang=language, voice_style=style)
    # wav: np.ndarray, shape = (1, num_samples)
    # duration: np.ndarray, shape = (1,)
        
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
    audio ,ms = trim_trailing_silence(audio_segment)
    cut_ms = ms /1000
    duration = duration - cut_ms

    return (audio, duration)