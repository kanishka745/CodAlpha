def hangman():
    # List of predefined words
    words = ["apple", "banana", "mango", "grape", "peach"]
    word = random.choice(words)  # Select a random word
    guessed_letters = []         # To store letters guessed by the player
    attempts_left = 6            # Total incorrect guesses allowed

    print("Welcome to Hangman!")
    print("_ " * len(word))     # Show blanks initially

    while attempts_left > 0:
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
        else:
            attempts_left -= 1
            print(f"Wrong! Attempts left: {attempts_left}")

        # Show current progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word.strip())

        # Check if all letters are guessed
        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You guessed the word!")
            break
    else:
        print(f"Sorry! You lost. The word was '{word}'.")

# Start the game
hangman() 
