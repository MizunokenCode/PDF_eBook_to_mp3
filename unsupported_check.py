from list_of_unsupportet_characters import *


def check(split_by_lines) -> list[str:str]:
    list_of_lines = []
    a = ""

    for line in split_by_lines:
        #if " " in line: # checks if the line as withe spaces
        words = line.split() #splits the line by withe spaces
        new_words = []
        for word in words:
            if any(char in word for char in unsupportet): #ckecks if any of the unsupported symbols are in the word
                letters = list(word) #splits the word in a list of letters
                new_letters = []
                for letter in letters:
                    if any(char in letter for char in unsupportet):#checks if any of the unsupported symbols are the letter
                        continue # if yes removes the letter
                    else:
                        new_letters.append(letter)
                letter_string="".join(new_letters) # forms a new string
                new_words.append(letter_string) # add's the string to the list of new words
                    

            else:
                new_words.append(word)# add's the string to the list of new words
        
        if all(len(word) == 0 for word in new_words):
            new_string = "".join(new_words)
            list_of_lines.append(new_string)
        else:
            new_string = " ".join(new_words) #joins the words into a string
            list_of_lines.append(new_string) #add's the new string tp the list_of_lines

        #elif any(char in line for char in unsupportet): #removes a line if its only unsupported fords and hase no space's
            

        #else:
         #   list_of_lines.append(line) # add's good lines to the list_of_lines

    return list_of_lines