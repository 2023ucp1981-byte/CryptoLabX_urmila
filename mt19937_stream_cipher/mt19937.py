import random

class MT19937:
    def __init__(self, seed):
        self.generator = random.Random(seed)

    def generate_number(self):
        return self.generator.getrandbits(32)

    def generate_bytes(self, length):
        result = bytearray()

        while len(result) < length:
            number = self.generate_number()
            result.extend(number.to_bytes(4, "big"))

        return bytes(result[:length])
