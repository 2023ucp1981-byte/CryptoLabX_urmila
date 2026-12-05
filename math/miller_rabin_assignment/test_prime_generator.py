
import unittest

from prime_generator import (
    decompose,
    miller_rabin,
    is_probable_prime,
    generate_candidate
)


class TestMillerRabin(unittest.TestCase):

    def test_decompose(self):
        d, s = decompose(12)
        self.assertEqual(d, 3)
        self.assertEqual(s, 2)

    def test_small_primes(self):
        self.assertTrue(miller_rabin(13, 2))
        self.assertTrue(miller_rabin(17, 3))

    def test_composite_numbers(self):
        self.assertFalse(miller_rabin(15, 2))
        self.assertFalse(miller_rabin(21, 2))

    def test_probable_prime(self):
        result, rounds = is_probable_prime(101)
        self.assertTrue(result)

    def test_candidate_generation(self):
        candidate = generate_candidate(512)
        self.assertEqual(candidate.bit_length(), 512)
        self.assertEqual(candidate % 2, 1)


if __name__ == "__main__":
    unittest.main()
