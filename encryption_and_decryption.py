message = str(input("Enter your message: "))
shift = int(input("enter you Shift: "))

encrypted_message = ""


for char in message:
    if char.isupper():
        encrypted_message += chr((ord(char) - ord("A") + shift) % 26 + ord("A"))
    elif char.islower():
        encrypted_message += chr((ord(char) - ord("a") + shift) % 26 + ord("a"))
    else:
        encrypted_message += char
        

print(encrypted_message)

decrypted_message = ""

for char in encrypted_message:
    if char.isupper():
        decrypted_message += chr((ord(char) - ord("A") - shift) % 26 + ord("A"))
    elif char.islower():
        decrypted_message += chr((ord(char) - ord("a") - shift) % 26 + ord("a"))
    else:
        decrypted_message += char

print(decrypted_message)
