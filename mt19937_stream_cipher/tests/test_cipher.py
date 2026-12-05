import unittest

from stream_cipher import encrypt, decrypt


class TestStreamCipher(unittest.TestCase):

    def test_encryption_decryption(self):
        plaintext = "Hello CryptoLab"
        seed = 12345

        ciphertext = encrypt(plaintext, seed)
        recovered = decrypt(ciphertext, seed)

        self.assertEqual(plaintext, recovered)

    def test_ciphertext_is_bytes(self):
        ciphertext = encrypt("Test Message", 12345)

        self.assertIsInstance(ciphertext, bytes)

    def test_empty_message(self):
        ciphertext = encrypt("", 12345)

        self.assertEqual(ciphertext, b"")


if __name__ == "__main__":
    unittest.main()
