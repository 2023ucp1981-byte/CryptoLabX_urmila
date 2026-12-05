from mt19937 import MT19937


def encrypt(plaintext, seed):
    generator = MT19937(seed)
    plaintext_bytes = plaintext.encode("utf-8")

    keystream = generator.generate_bytes(len(plaintext_bytes))

    ciphertext = bytes(
        a ^ b for a, b in zip(plaintext_bytes, keystream)
    )

    return ciphertext


def decrypt(ciphertext, seed):
    generator = MT19937(seed)

    keystream = generator.generate_bytes(len(ciphertext))

    plaintext = bytes(
        a ^ b for a, b in zip(ciphertext, keystream)
    )

    return plaintext.decode("utf-8")
