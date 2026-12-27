from pydub import AudioSegment
from pydub.silence import detect_leading_silence


def trim_trailing_silence(
        audio: AudioSegment, #defines the "silence" and the min delay
        silence_tresh_db :int =-45.0, 
        keep_paus_ms :int = 250,
        chunk_size_ms :int = 10
        ) -> tuple:
 
    reversed_audio = audio.reverse() #reverses the audio to find the "leading silence"
    ms_to_trim = detect_leading_silence(
        reversed_audio,
        silence_threshold=silence_tresh_db,
        chunk_size=chunk_size_ms
    )
    ms_to_cut= max(0,ms_to_trim - keep_paus_ms) #subtracts the keep paus so the paus is always at least keel_paus_ms

    if ms_to_cut == 0: #if the value is 0 no aduio will be cut
        return (audio , ms_to_cut)

    return (audio[:-ms_to_cut] ,ms_to_cut) #cuts and returns audio