student_dict = {
    "student": ["Angela", "James", "Lily"], 
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas as pd
student_data_frame = pd.DataFrame(student_dict)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
    pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

nato_df = pd.read_csv("nato_phonetic_alphabet.csv")

nato_dic = {row.letter: row.code for i, row in nato_df.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

# is_on = True
#
# while is_on:
#     user_word = input("Enter a word: ").upper()
#     try:
#         nato_output = [nato_dic[letter] for letter in user_word]
#         print(nato_output)
#         is_on = False
#     except KeyError:
#         print("Sorry, only letters in the alphabet please.")

is_on = True
while is_on:
    user_word = input("Enter a word: ").upper()
    nato_output = [nato_dic[letter] for letter in user_word if letter in nato_dic.keys()]
    if len(nato_output) > 0:
        if len(nato_output) < len(user_word):
            print("Non alphabetic characters skipped")
        print(nato_output)
        is_on = False

    if len(nato_output) == 0:
        print("Sorry, only letters in the alphabet please.")

