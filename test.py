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
    letters_in_word = set(word)
    alphabet = set(string.ascii_uppercase)
    used_letters = set()

    while len(letters_in_word) > 0:
        print("You've chosen the letters: " + ", ".join(used_letters))
        word_list = [letter if letter in used_letters else "-" for letter in word]  # Get a better understanding about how this syntax works.

        print("The word currently is " + " ".join(word_list))

        user_input = input("Type a character: ").upper()

        if user_input not in alphabet:
            print("Invalid character! Please input a letter from the alphabet.")
        elif user_input in used_letters:
            print("You already guessed that letter. Please choose another.")
        elif user_input in alphabet:
            used_letters.add(user_input)
            if user_input in letters_in_word:
                letters_in_word.remove(user_input)
        else:
            print(f"Congrats! You win!") 



hangman()