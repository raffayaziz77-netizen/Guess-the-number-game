logo="""                                                  /$$     /$$                                                         /$$                          
                                                         | $$    | $$                                                        | $$                          
  /$$$$$$  /$$   /$$  /$$$$$$   /$$$$$$$ /$$$$$$$       /$$$$$$  | $$$$$$$   /$$$$$$        /$$$$$$$  /$$   /$$ /$$$$$$/$$$$ | $$$$$$$   /$$$$$$   /$$$$$$ 
 /$$__  $$| $$  | $$ /$$__  $$ /$$_____//$$_____/      |_  $$_/  | $$__  $$ /$$__  $$      | $$__  $$| $$  | $$| $$_  $$_  $$| $$__  $$ /$$__  $$ /$$__  $$
| $$  \ $$| $$  | $$| $$$$$$$$|  $$$$$$|  $$$$$$         | $$    | $$  \ $$| $$$$$$$$      | $$  \ $$| $$  | $$| $$ \ $$ \ $$| $$  \ $$| $$$$$$$$| $$  \__/
| $$  | $$| $$  | $$| $$_____/ \____  $$\____  $$        | $$ /$$| $$  | $$| $$_____/      | $$  | $$| $$  | $$| $$ | $$ | $$| $$  | $$| $$_____/| $$      
|  $$$$$$$|  $$$$$$/|  $$$$$$$ /$$$$$$$//$$$$$$$/        |  $$$$/| $$  | $$|  $$$$$$$      | $$  | $$|  $$$$$$/| $$ | $$ | $$| $$$$$$$/|  $$$$$$$| $$      
 \____  $$ \______/  \_______/|_______/|_______/          \___/  |__/  |__/ \_______/      |__/  |__/ \______/ |__/ |__/ |__/|_______/  \_______/|__/      
 /$$  \ $$                                                                                                                                                 
|  $$$$$$/                                                                                                                                                 
 \______/                                                                                                                                                   """

print(logo)
print("welcome to guess the number game.")
import random

def random_number():
    """returns a random number between 1-100"""
    secret_number=random.randint(0,100)
    return secret_number
secret_number=random_number()
print("I am thinking of a number between 1-100")
difficulty=input("choose difficulty. 'easy' or 'hard'? ").lower()

game_over=False
if difficulty=="easy":
    guesses_made=10
    while guesses_made>=1 and not game_over:
        print(f"you have {guesses_made} guesses left.")
        guess=int(input("guess a number: "))
        guesses_made-=1
        if guess==secret_number:
            print(f"you guessed it! The answer was {secret_number}")
            game_over=True
        elif guess>secret_number:
            print("higher!")
        elif guess<secret_number:
            print("lower!")

if difficulty=="hard":
    guesses_made=5
    while guesses_made>=1 and not game_over:
        print(f"you have {guesses_made} guesses left.")
        guess=int(input("guess a number: "))
        guesses_made-=1
        if guess==secret_number:
            print(f"you guessed it! The answer was {secret_number}")
            game_over=True
        elif guess>secret_number:
            print("higher!")
        elif guess<secret_number:
            print("lower!")
                     
print("game over!")        