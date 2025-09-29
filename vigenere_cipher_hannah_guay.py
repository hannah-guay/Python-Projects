# Homework #1
# Hannah Guay | Submission Date: 09/20/2025
# VIGENERE CIPHER #

""" Encrypts text via Vigenere Cipher
        Parameters:
            text: str
                text to be encrypted
            key: str
                keyword that determines the shift for encryptions

                Returns:
                    Plain Text
                    Encrypted Text
                    Decrypted Text
            """

def vigenere_cipher(text, key, decrypt=False): # Create Vigenere Cipher function
    characters_to_encrypt = 'abcdefghijklmnopqrstuvwxyz0123456789' # set of characters the cipher works on
    encrypted = '' # empty string
    key = key.lower() # converts the input key to all lowercase
    key_length = len(key) # length of the key
    key_index = 0 # Signals which position of the key we are using currently

    for character in text.lower():
        # Ignore spaces and punctuation in encryption:
        if character in characters_to_encrypt:
            # Find the position of the key letter in the alphabet for each character
            # Loop over every character in input to encrypt
            shift = characters_to_encrypt.find(key[key_index % key_length])
            # Find where current plaintext character is in characters_to_encrypt:
            character_index = characters_to_encrypt.find(character)
            # Apply shift to determine encryption character: add for encrypt, subtract for decrypt
            if decrypt: # If decrypt=True, then apply the negative shift
                new_index = (character_index - shift) % len(characters_to_encrypt) # % len(characters_to_encrypt) allows for wrapping from 9 back to a
            else:
                new_index = (character_index + shift) % len(characters_to_encrypt)
            encrypted += characters_to_encrypt[new_index]             # Apply new letter to character, move to the next key character for the next shift
            key_index += 1 # This moves the encryption to the next character in increments of 1
        else:
            encrypted += character
    return encrypted


def main():
    # Enter inputs for plaintext and encryption key
    plaintext = input('Enter plaintext? ').lower()
    key = input('Enter key? ').lower()

    # Apply function for encrypted text
    encrypted_text = vigenere_cipher(plaintext, key)
    print(f'Plain Text: {plaintext}') # Print original plaintext
    print(f'Encrypted Text: {encrypted_text}') # Print Encrypted Text

    # Apply function to decrypt text
    decrypted_text = vigenere_cipher(encrypted_text, key, decrypt=True)
    print(f'Decrypted Text: {decrypted_text}') # Print Decrypted Text

if __name__ == '__main__':
    main()