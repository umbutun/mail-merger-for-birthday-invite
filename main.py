#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".

with open("./Input/Letters/starting_letter.txt") as text:
    raw_letter = text.read()

with open("./Input/Names/invited_names.txt") as name_txt:
    name_list_raw = name_txt.readlines()

for name in name_list_raw:
    new_name = name.strip("\n")
    letter_txt = raw_letter.replace("[name]", new_name)
    with open(f"./Output/ReadyToSend/{new_name}", mode="w") as letter_file:
        letter_file.write(letter_txt)



#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp