# Project-2-
A Python script that encrypts and decrypts messages using the Caesar cipher (shifting letters in the alphabet by a chosen number). Made as a learning project
Caesar Cipher (Python)
A simple, lightweight Python implementation of the Caesar Cipher algorithm that supports both encryption and decryption while preserving character casing and non-alphabetic characters.

📌 Features
Full ASCII Case Support: Separately handles uppercase (A–Z) and lowercase (a–z) letters using offset ASCII calculations.

Preserves Non-Alphabetic Characters: Keeps spaces, numbers, and special punctuation (!, @, #, etc.) intact without modifying them.

Automatic Wrap-Around: Utilizes modular arithmetic (% 26) to seamlessly loop past the ends of the alphabet (e.g., 'Z' shifted by 1 wraps around to 'A').

Symmetric Decryption: Automatically decrypts the encrypted message back to its original plaintext by reversing the shift direction.

🛠️ How It Works
Input: Prompts the user for a secret message string and a numerical shift key.

Encryption: Iterates through each character:

Uppercase (isupper()): Shifts relative to ASCII base ord("A") (65).

Lowercase (islower()): Shifts relative to ASCII base ord("a") (97).

Other: Appends unchanged.

Decryption: Re-evaluates the encrypted output using identical logic, but subtracts the shift value instead of adding it.

🚀 Usage Example
Plaintext
Enter your message: Hello, World! 123
Enter your shift: 3

Encrypted: Khoor, Zruog! 123
Decrypted: Hello, World! 123
