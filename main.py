import pandas as pd

nato_data = pd.read_csv("Data_Frame_Project/NATO_Alphabet_Project/nato_phonetic_alphabet.csv")
nato_data_dict = {row.letter: row.code for (index, row) in nato_data.iterrows()}
# print(nato_data_dict)

def generate_code_words():
    user_input = input("Enter a word: ").upper()
    try:
        code_words = [nato_data_dict[letter] for letter in user_input]
                
    except KeyError:
        print("Sorry, only letters in the alphabet are allowed.")
        generate_code_words()
        
    else:
        print(code_words) 
        
generate_code_words()
    
