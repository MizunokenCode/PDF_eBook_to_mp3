from pydub import AudioSegment
from pydub.silence import detect_leading_silence


def trim_trailing_silence(
        audio: AudioSegment,
        silence_tresh_db :int =-45.0,
        keep_paus_ms :int = 250,
        chunk_size_ms :int = 10
        ) :
 
    reversed_audio = audio.reverse()
    ms_to_trim = detect_leading_silence(
        reversed_audio,
        silence_threshold=silence_tresh_db,
        chunk_size=chunk_size_ms
    )
    ms_to_cut= max(0,ms_to_trim - keep_paus_ms)

    if ms_to_cut == 0:
        return (audio , ms_to_cut)

    return (audio[:-ms_to_cut] ,ms_to_cut)