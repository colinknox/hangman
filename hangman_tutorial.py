import random
from words import nouns

# noun_to_guess = random.choice(nouns)
# print(f"NOUN TO GUESS: {noun_to_guess}")

def get_valid_word(words):
    word_to_guess = random.choice(words)

    while "-" in word_to_guess or " " in word_to_guess:
        word_to_guess = random.choice(words)

    return word_to_guess.upper()

# test = get_valid_word(nouns)
# print(f"TEST: {test}")