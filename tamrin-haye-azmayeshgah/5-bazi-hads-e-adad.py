"""
Tamrin 5: Number Guessing Game
"""
import random

LEVELS = {
    "1": ("Easy", 1, 20, 7),
    "2": ("Medium", 1, 50, 6),
    "3": ("Hard", 1, 100, 5),
}


def play():
    while True:
        print("\n--- Number Guessing Game ---")
        print("1. Easy (1-20, 7 chance)")
        print("2. Medium (1-50, 6 chance)")
        print("3. Hard (1-100, 5 chance)")
        choice = input("Level ra entekhab konid: ").strip()
        if choice not in LEVELS:
            print("Entekhab namotabar ast.")
            continue

        level, low, high, chances = LEVELS[choice]
        secret_number = random.randint(low, high)
        print(f"Level: {level} | Adad beyn {low} ta {high} | Chance: {chances}")
        won = False

        while chances > 0:
            try:
                guess = int(input("Hadse shoma: "))
            except ValueError:
                print("Lotfan faghat adad vared konid.")
                continue
            if not low <= guess <= high:
                print(f"Adad bayad beyn {low} ta {high} bashad.")
                continue

            chances -= 1
            if guess == secret_number:
                print(f"Afarin! Adad dorost {secret_number} bood.")
                won = True
                break
            if guess < secret_number:
                print("Adad shoma koochaktar az adad asli ast.")
            else:
                print("Adad shoma bozorgtar az adad asli ast.")
            print(f"Chance baghimande: {chances}")

        if not won:
            print(f"Chance-ha tamam shod. Adad asli: {secret_number}")

        again = input("Dobare bazi konim? (y/n): ").strip().lower()
        if again not in ("y", "yes", "bale"):
            break


if __name__ == "__main__":
    play()
