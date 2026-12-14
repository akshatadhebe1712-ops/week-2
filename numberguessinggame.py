# OOP Based Number Guessing Game

import random


class NumberGuessingGame:

    def __init__(self):
        self.__secret_number = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 7

    def check_guess(self, guess):
        self.attempts += 1

        if guess < self.__secret_number:
            print("Too Low! Try a higher number.")
            return False

        elif guess > self.__secret_number:
            print("Too High! Try a lower number.")
            return False

        else:
            print("Congratulations! You guessed the correct number.")
            print("Total Attempts:", self.attempts)
            return True

    def start_game(self):

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100.")
        print("You have 7 attempts.")

        while self.attempts < self.max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                if self.check_guess(guess):
                    return

                remaining = self.max_attempts - self.attempts
                print("Attempts Remaining:", remaining)

            except ValueError:
                print("Please enter a valid number!")

        print("\nGame Over!")
        print("You have used all your attempts.")
        print("The correct number was:", self.__secret_number)


# Main Program

game = NumberGuessingGame()
game.start_game()
