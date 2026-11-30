import random

max_lives = 3

def intro():
    print("Welcome to the Escape Room Game..")
    print("Solve the Mystery with Brain")

def door_one():
    answer = int(input("Enter the answer: 9 * 8 + 7"))
    return True if answer == 79 else False

def door_two(attempts=2):
    secret = "mystery"
    tries = 0
    while tries < attempts:
        guess = input("Guess the Word: ").lower()
        if guess == "":
            continue
        if guess == secret:
            return True
        tries += 1
        print("Wrong Word")
    return False

def door_three(start=1, end=5):
    lucky = random.randint(start, end)
    for i in range(2):
        guess = int(input("Guess the Number(1-5): "))
        if guess == lucky:
            return True
        print("Wrong Number")
    return False

def reward_part(*badges):
    """Variable Length Arguments"""
    return random.choice(badges)

def escape_room():
    """Main Game"""
    lives = max_lives
    collected_badges = set()
    while True:
        print("\nChoose a Door: ")
        print("1. Math Door")
        print("2. Pattern Door")
        print("3. Puzzle Door")
        print("Exit Game")

        choice = input("Your Choice: ")
        if choice == "1":
            if door_one():
                collected_badges.add(reward_part("Logic Master", "Math Whiz"))
                print("Door Unlocked")
            else:
                lives -= 1
        elif choice == "2":
            if door_two():
                collected_badges.add(reward_part("Pro Thinker", "Pattern Pro"))
                print("Door Unlocked")
            else:
                lives -= 1
        elif choice == "3":
            if door_three():
                collected_badges.add(reward_part("Lucky Star", "Risk Taker"))
                print("Door Unlocked")
            else:
                lives -= 1
        elif choice == "4":
            break

        else:
            print("Invalid Door --> Enter Between 1-4")

        print(f"Lives Left: {lives}")
        print(f"Badges Collected: {collected_badges}")

        if lives == 0:
            print("Game Over")
            break

    print(" Game Ended Thank You for Playing")

def main():
    intro()
    escape_room()

if __name__ == "__main__":
    main()