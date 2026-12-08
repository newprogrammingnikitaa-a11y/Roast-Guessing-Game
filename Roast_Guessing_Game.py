import random

def main():
    secret =[1,2,3,4,5]
    secret_number = random.choice(secret)
    user = input("Please give your name: ").strip().title()

    while True:
        try:
            guess = int(input('Give me input from 1-5 :' ))
        except ValueError:
            print(f"{user}, That is not even a valid number! 🤦")
            continue
        if guess == secret_number:
            print(f"Great guess Sherlock {user}!! Here is your Prize 🦄.")
            break
        if guess != secret_number:
            print(f"WRONG {user} !!! lets go back to kindergarten 🏫. ")
                    
if __name__ == "__main__":
    main()