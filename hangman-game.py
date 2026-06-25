import random

# ===== HANGMAN GAME =====
# Player guesses letters to reveal a hidden word
# Limit: 6 incorrect guesses

def display_hangman(tries):
    """Display hangman visual based on remaining tries"""
    stages = [  # Final state: head, torso, both arms, and both legs
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        ''',
        # Head, torso, both arms, and one leg
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        ''',
        # Head, torso, and both arms
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        ''',
        # Head, torso, and one arm
        '''
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        ''',
        # Head and torso
        '''
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        ''',
        # Head
        '''
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        ''',
        # Initial empty state
        '''
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        '''
    ]
    return stages[tries]


def get_word():
    """Return a random word from the predefined list"""
    words = [
        # Programming
        'python', 'hangman', 'computer', 'programmer', 'algorithm',
        'function', 'variable', 'database', 'software', 'javascript',
        # Animals
        'elephant', 'penguin', 'butterfly', 'dolphin', 'giraffe',
        # Nature
        'mountain', 'rainbow', 'thunder', 'volcano', 'forest',
        # Objects
        'telephone', 'keyboard', 'microphone', 'telescope', 'bicycle',
        # Sports
        'basketball', 'volleyball', 'badminton', 'cricket', 'tennis'
    ]
    return random.choice(words).upper()


def display_board(word, guessed_letters):
    """Display the current state of the word with blanks"""
    display = ''
    for letter in word:
        if letter in guessed_letters:
            display += letter + ' '
        else:
            display += '_ '
    return display


def play():
    """Main game loop"""
    word = get_word()
    guessed_letters = set()
    wrong_guesses = set()
    incorrect_count = 0
    max_incorrect = 6
    
    print("=" * 50)
    print("WELCOME TO HANGMAN!")
    print("=" * 50)
    print(f"\nThe word has {len(word)} letters.\n")
    
    # Main game loop
    while incorrect_count < max_incorrect:
        # Display current game state
        print(display_hangman(incorrect_count))
        print(f"\nWord: {display_board(word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Wrong guesses left: {max_incorrect - incorrect_count}")
        
        # Check if player won
        if all(letter in guessed_letters for letter in word):
            print("\n" + "=" * 50)
            print(f"🎉 YOU WON! The word was: {word}")
            print("=" * 50)
            return
        
        # Get player input
        guess = input("\nGuess a letter: ").upper()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!")
            continue
        
        if guess in guessed_letters or guess in wrong_guesses:
            print("❌ You already guessed that letter!")
            continue
        
        # Check if guess is correct
        if guess in word:
            guessed_letters.add(guess)
            print(f"✓ Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses.add(guess)
            incorrect_count += 1
            print(f"✗ Sorry! '{guess}' is not in the word.")
    
    # Player lost
    print(display_hangman(incorrect_count))
    print("\n" + "=" * 50)
    print(f"💀 GAME OVER! The word was: {word}")
    print("=" * 50)


def main():
    """Start the game and handle replay"""
    while True:
        play()
        
        # Ask if player wants to play again
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()