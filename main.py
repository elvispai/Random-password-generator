import random
import string

print("Random password generator.")
client_length = int(input("Enter the length of the password: "))

letters = string.ascii_letters      # a-z + A-Z
numbers = string.digits             # 0-9
# symbols = string.punctuation        # !@#$%^&* etc.

all_characters = letters + numbers

password = []

for _ in range(client_length):
    password.append(random.choice(all_characters))


final_password = "".join(password)

print("Password Generated.")
print(f"\n{final_password}")
print()
