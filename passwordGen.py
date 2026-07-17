import random
import string

length = int(input("Enter password length (minimum 4): "))

if length < 4:
    print("Password length must be at least 4.")
else:
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    characters = string.ascii_letters + string.digits + string.punctuation

    for _ in range(length - 4):
        password.append(random.choice(characters))

    random.shuffle(password)

    print("Generated Password:", "".join(password))