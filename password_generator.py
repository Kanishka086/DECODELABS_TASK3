# Random Password Generator
# DecodeLabs Project 3
# Author: Kanishka Jain

import random
import string

print("=" * 40)
print("     RANDOM PASSWORD GENERATOR")
print("=" * 40)

while True:
    try:
        length = int(input("\nEnter password length: "))

        if length < 4:
            print("Password length should be at least 4.")
            continue

        characters = string.ascii_letters + string.digits

        password = ''.join(random.choice(characters) for _ in range(length))

        print("\nGenerated Password:")
        print(password)

        again = input("\nGenerate another password? (y/n): ").lower()

        if again != 'y':
            print("\nThank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")