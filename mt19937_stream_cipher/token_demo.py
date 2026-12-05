import random
import time
import secrets


def predictable_token_demo():
    print("=== Predictable Token Demonstration ===")

    timestamp = int(time.time())

    generator = random.Random(timestamp)

    token = generator.getrandbits(64)

    print("Simulated timestamp:", timestamp)
    print("Demo token:", token)

    print("\nWarning:")
    print("Python random is not suitable for security tokens.")


def secure_token_demo():
    print("\n=== Secure Token Demonstration ===")

    token = secrets.token_hex(16)

    print("Secure random token:", token)


if __name__ == "__main__":
    predictable_token_demo()
    secure_token_demo()
