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
# print(nato_df)

nato_dic = {row.letter: row.code for index, row in nato_df.iterrows()}
# print(nato_dic)
# print(nato_dic["A"])

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

# user_letters_list = list(input("Enter a word: ").upper())
# print(user_letters_list)

# user_nato_dic = {letter:code for letter, code in nato_dic.items() if letter in user_letters_list}
# print(user_nato_dic)
#
# user_nato_list = [code for letter, code in user_nato_dic.items()]
# print(user_nato_list)

# final_nato_list = [code for letter, code in nato_dic.items() if letter in user_letters_list]
# print(final_nato_list)

# string is iterable, do not need to convert it into a list
user_word = input("Enter a word: ").upper()
# user_nato = [code for letter, code in nato_dic.items() if letter in user_word]
# print(user_nato)

nato_output = [nato_dic[letter] for letter in user_word]
print(nato_output)