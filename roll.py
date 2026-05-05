import os
import random
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def roll_dice():
    return random.randint(1, 6)

def play_game(player_name, guess):
    dice = roll_dice()

    prompt = f"""
    Player name: {player_name}
    Player guessed: {guess}
    Dice rolled: {dice}

    If guess matches dice, congratulate the player.
    Otherwise, say they lost and reveal the dice number.
    Keep it short.
    """

    response = client.chat.completions.create(
        model="compound-beta",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    name = input("Enter your name: ")

    while True:
        try:
            guess = int(input("Guess the dice (1-6): "))

            if guess < 1 or guess > 6:
                print("Invalid number! Please enter a number between 1 and 6.\n")
                continue

            break  # valid input → exit loop

        except ValueError:
            print("Invalid input! Please enter a number only.\n")

    print(play_game(name, guess))