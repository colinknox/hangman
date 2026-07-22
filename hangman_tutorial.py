import random
from words import nouns
import string

def get_valid_word(word):
    word_to_guess = random.choice(word)

    while "-" in word_to_guess or " " in word_to_guess:
        word_to_guess = random.choice(word)
    
    return word_to_guess.upper()

def hangman():
    word = get_valid_word(nouns)
    letters_in_word = set(word)
    print(f"LETTERS IN WORD: {letters_in_word}")
    alphabet = set(string.ascii_uppercase)
    used_letters = set()

    user_input = input("Type anything: ").upper()

    if user_input not in used_letters:
        used_letters.add(user_input)
    elif user_input in letters_in_word:
        letters_in_word.remove(user_input)

    print(f"WORD: {word}")
    print(f"LETTERS IN WORD: {letters_in_word}")
    print(f"USED INPUT: {user_input}")
    print(f"USED LETTERS: {used_letters}")

debug = hangman()
print(debug)