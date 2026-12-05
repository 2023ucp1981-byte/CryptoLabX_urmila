from stream_cipher import encrypt, decrypt
from token_demo import (
    predictable_token_demo,
    secure_token_demo
)


def main():
    print("=" * 45)
    print("       MT19937 STREAM CIPHER LAB")
    print("=" * 45)

    plaintext = "A" * 14

    seed = 12345

    print("\nOriginal Plaintext:", plaintext)

    ciphertext = encrypt(plaintext, seed)

    print("Encrypted (HEX):", ciphertext.hex())

    recovered = decrypt(ciphertext, seed)

    print("Decrypted Plaintext:", recovered)

    print("\nEncryption Successful:",
          recovered == plaintext)

    predictable_token_demo()
    secure_token_demo()


if __name__ == "__main__":
    main()
