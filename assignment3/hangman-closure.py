def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        guesses.append(letter)
        display_word = " ".join(
            character if character in guesses else "_" 
            for character in secret_word
        )
        print(display_word)
        return "_" not in display_word

    return hangman_closure
secret_word = input("Enter a secret word: ")
game = make_hangman(secret_word)
finished = False
while not finished:
    letter = input("Guess a letter: ")
    finished = game(letter)

