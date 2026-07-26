
# Task 4: Closure Practice

def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        letter = letter.lower()
        if letter and letter not in guesses:
            guesses.append(letter)

        displayed_word = "".join(
            [char if char.lower() in guesses else "_" for char in secret_word]
        )
        print(displayed_word)

        # Check if all unique alphabetic letters in secret_word have been guessed
        word_letters = set([c.lower() for c in secret_word if c.isalpha()])
        return word_letters.issubset(set(guesses))

    return hangman_closure


if __name__ == "__main__":
    print("Executing Task 4: Hangman Game")
    secret = input("Enter the secret word: ").strip()

    # Clear terminal space to hide secret word
    print("\n" * 50)

    game = make_hangman(secret)
    game_over = False

    while not game_over:
        user_guess = input("Guess a letter: ").strip()
        if user_guess:
            game_over = game(user_guess[0])

    print("Congratulations! You guessed the word!")