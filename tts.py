from pydub import AudioSegment
from text import get_text
import nltk
from split300 import split_300
from synthesize import synthesize
from constans import *
from pathlib import Path


def tts(source:str,output_dir :str, voice :str, language :str, search_word :str, file_check :str)-> None: #creating .wav files and converting them to .mp3
    dict= get_text (source, search_word)
    #nltk.download('punkt_tab')
    
    for key in dict:
        title_mp3 = key + ".mp3"

        file_path = Path(f"{output_dir}/{title_mp3}")
        if file_check == True:
            if file_path.is_file():
                print("====================================================")
                print(f"file {title_mp3} skipped because {file_path} already exist")
                print("====================================================")
                continue
        
        
        # creating empty audio segment
        combined = AudioSegment.empty()
        combined_dur = 0.0
        
        
        list_of_chunks = nltk.sent_tokenize(dict[key])
        print("====================================================")
        print(f"generating audio for {key}")
        print(f"Languages: {language}")
        print(f"Voice Style {voice}")
        print("====================================================")

        for i in range(len(list_of_chunks)):
            print("====================================================")
            print(f"processing chunk {i+1} of {len(list_of_chunks)} chunks ")

            if len(list_of_chunks[i]) > MAX_CHUNK_SIZE:
                chunk_dur = 0
                split_chunk = split_300(list_of_chunks[i]) #splits a longer chunk longer than 300 in smaler parts
                for chunk in split_chunk: #goes over every smaler chunk to make its audio
                    audio , duration = synthesize(chunk,language,voice)
                    combined += audio
                    combined_dur += duration
                    chunk_dur += duration
                    print(f"genegated {duration}s audio for sup chunk in {i+1}")
                print(f"generated {chunk_dur}s of audio for Chunk {i+1}")
                print("====================================================")
            
            
            
            else: #if the chunk is shorter than 300 make its audio the normal way
                audio, duration = synthesize(list_of_chunks[i],language, voice)
                
                combined += audio
                combined_dur += duration
                print(f"generated {duration}s of audio for Chunk {i+1}")
                print("====================================================")
        
        combined.export(f"{output_dir}/{title_mp3}",format="mp3", bitrate="192k")
        #exports aduio_segment in the path with the name as mp3 formart and 192k bitrate
        print("====================================================")
        print(f"generated {title_mp3} with a duration of {combined_dur}s")
        print(f"at Location: {output_dir}")
        print("====================================================")
        
        
    