"""
Tamrin 4: Barresi ghavi boodan va pishnahad password
"""
import secrets
import string

MIN_LENGTH = 8
SPECIALS = "!@#$%^&*()-_=+[]{};:,.?/"

def check_password(password):
    checks = {
        "Hadaghal 8 character": len(password) >= MIN_LENGTH,
        "Harf koochak English": any(c in string.ascii_lowercase for c in password),
        "Harf bozorg English": any(c in string.ascii_uppercase for c in password),
        "Adad": any(c in string.digits for c in password),
        "Character khas": any(c in SPECIALS for c in password),
    }
    return checks


def generate_password(length=12):
    if length < MIN_LENGTH:
        length = MIN_LENGTH
    # Yek character az har group baraye garanty shodan tamame shart-ha
    chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SPECIALS),
    ]
    all_chars = string.ascii_letters + string.digits + SPECIALS
    chars.extend(secrets.choice(all_chars) for _ in range(length - len(chars)))
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main():
    password = input("Ramz-e oboor ra vared konid: ")
    checks = check_password(password)
    if all(checks.values()):
        print("Ramz-e oboor ghavi ast. Tamame shart-ha ra dare.")
        return

    print("Ramz-e oboor zaeef ast.")
    print("Shart-haye رعایت نشده:")
    for condition, passed in checks.items():
        if not passed:
            print(f"- {condition}")
    print(f"Password-e pishnahadi: {generate_password()}")


if __name__ == "__main__":
    main()
