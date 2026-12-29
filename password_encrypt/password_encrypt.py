import random
import string

chars = string.punctuation + string.ascii_letters + string.digits
chars = list(chars)
key = chars.copy()

random.shuffle(key)

plain_text = input("Enter the password to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Original password: {plain_text}")
print(f"Encrypted password: {cipher_text}")