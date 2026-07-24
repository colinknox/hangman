from words import nouns
import random
import string

def get_valid_word(words):
    word = random.choice(words)

    while "-" in word or " " in word:
        word = random.choice("words")

    return word.upper()

def hangman():
    word = get_valid_word(nouns)
    print(f"WORD: {word}")
    letters_in_word = set(word)
    print(f"LETTERS IN WORD BEFORE: {letters_in_word}")
    alphabet = set(string.ascii_uppercase)
    used_letters = set()
    print(f"USED LETTERS BEFORE: {used_letters}")
    guesses = 10

    while len(letters_in_word) > 0:
        user_input = input("Type a character: ").upper()
        print(f"USER INPUT: {user_input}")

        if user_input not in alphabet:
            print("Invalid character! Please input a letter from the alphabet.")
        if user_input in used_letters:
            print("You already guessed that letter. Please choose another.")
        if user_input in alphabet:
            used_letters.add(user_input)
            if user_input in letters_in_word:
                letters_in_word.remove(user_input)
        if guesses == 0:
            print(f"You lose! The word was {word}") 

        print(f"LETTERS IN WORD AFTER: {letters_in_word}")
        print(f"USED LETTERS AFTER: {used_letters}")



hangman()