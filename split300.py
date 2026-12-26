from constans import *


def split_300(text :str, limit:int = MAX_CHUNK_SIZE) -> list[str]:
    chunks :list =[]
    while len(text) > limit: # as long as the text is longer than the limit
        split_index = text.rfind("\n",0, limit) #searches for the last "\n" before the limit
        if split_index == -1: # if not "\n"  found breaks at the char limit
            split_text = text[:limit]
            text = text[limit:]
            chunks.append(split_text)
        else: # splits the text at the last found "\n" before the limit
            split_text = text[:split_index]
            text= text[split_index:]
            chunks.append(split_text)
    else: # when the text is smaler than the limit appending it to chunks
        chunks.append(text)

    return chunks