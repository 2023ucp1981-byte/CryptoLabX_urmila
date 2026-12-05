
import os
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


BLOCK_SIZE = 16


# ============================================================
# PART 1: PKCS#7 PADDING
# ============================================================

def pkcs7_pad(data):
    padding_length = BLOCK_SIZE - (len(data) % BLOCK_SIZE)
    padding = bytes([padding_length]) * padding_length
    return data + padding


def pkcs7_unpad(data):
    if len(data) == 0 or len(data) % BLOCK_SIZE != 0:
        raise ValueError("Invalid padding")

    padding_length = data[-1]

    if padding_length < 1 or padding_length > BLOCK_SIZE:
        raise ValueError("Invalid padding")

    expected_padding = bytes([padding_length]) * padding_length

    if data[-padding_length:] != expected_padding:
        raise ValueError("Invalid padding")

    return data[:-padding_length]


# ============================================================
# PART 2: AES-CBC ENCRYPTION
# ============================================================

def encrypt(plaintext, key):

    iv = get_random_bytes(BLOCK_SIZE)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    padded_plaintext = pkcs7_pad(plaintext)

    ciphertext = cipher.encrypt(padded_plaintext)

    return iv, ciphertext


# ============================================================
# PART 3: PADDING ORACLE
# ============================================================

class PaddingOracle:

    def __init__(self, key):
        self.key = key
        self.query_count = 0

    def check(self, iv, ciphertext):

        self.query_count += 1

        if len(iv) != BLOCK_SIZE:
            return False

        if len(ciphertext) == 0 or len(ciphertext) % BLOCK_SIZE != 0:
            return False

        try:
            cipher = AES.new(self.key, AES.MODE_CBC, iv)

            plaintext = cipher.decrypt(ciphertext)

            pkcs7_unpad(plaintext)

            return True

        except ValueError:
            return False


# ============================================================
# PART 4: PADDING ORACLE ATTACK
# ============================================================

def padding_oracle_attack(iv, ciphertext, oracle):

    if len(iv) != BLOCK_SIZE:
        raise ValueError("Invalid IV length")

    if len(ciphertext) == 0 or len(ciphertext) % BLOCK_SIZE != 0:
        raise ValueError("Invalid ciphertext length")

    blocks = [
        ciphertext[i:i + BLOCK_SIZE]
        for i in range(0, len(ciphertext), BLOCK_SIZE)
    ]

    recovered_plaintext = b""

    previous_block = iv

    for block_number, current_block in enumerate(blocks):

        print()
        print("=" * 60)
        print("Attacking ciphertext block:", block_number + 1)
        print("=" * 60)

        original_previous = previous_block

        intermediate = [0] * BLOCK_SIZE
        recovered = [0] * BLOCK_SIZE

        # Recover bytes from right to left.

        for byte_position in range(BLOCK_SIZE - 1, -1, -1):

            padding_value = BLOCK_SIZE - byte_position

            found = False

            modified_previous = bytearray(original_previous)

            # Prepare already recovered bytes.

            for j in range(byte_position + 1, BLOCK_SIZE):

                modified_previous[j] = (
                    intermediate[j] ^ padding_value
                )

            # Try possible byte values.

            for guess in range(256):

                modified_previous[byte_position] = guess

                valid = oracle.check(
                    bytes(modified_previous),
                    current_block
                )

                if not valid:
                    continue

                # Confirm valid padding to avoid false positives.
                # Changing an earlier byte should not affect
                # one-byte padding.

                if byte_position > 0:

                    confirmation_block = bytearray(modified_previous)

                    confirmation_block[byte_position - 1] ^= 1

                    confirmed = oracle.check(
                        bytes(confirmation_block),
                        current_block
                    )

                    if not confirmed:
                        continue

                # Recover intermediate byte.

                intermediate[byte_position] = (
                    guess ^ padding_value
                )

                # Recover original plaintext byte.

                recovered[byte_position] = (
                    intermediate[byte_position]
                    ^ original_previous[byte_position]
                )

                print(
                    "Recovered byte:",
                    byte_position,
                    "=>",
                    chr(recovered[byte_position])
                    if 32 <= recovered[byte_position] <= 126
                    else hex(recovered[byte_position])
                )

                found = True
                break

            if not found:

                raise RuntimeError(
                    "Could not recover byte at position "
                    + str(byte_position)
                )

        recovered_block = bytes(recovered)

        print("\nRecovered block:", repr(recovered_block))

        recovered_plaintext += recovered_block

        previous_block = current_block

    # Remove original PKCS#7 padding.

    recovered_plaintext = pkcs7_unpad(recovered_plaintext)

    return recovered_plaintext


# ============================================================
# PART 5: SAVE REPORT
# ============================================================

def save_report(plaintext, query_count):

    project_root = Path(__file__).resolve().parent.parent

    output_directory = project_root / "outputs"

    output_directory.mkdir(exist_ok=True)

    report_path = output_directory / "padding_oracle_report.txt"

    with open(report_path, "w", encoding="utf-8") as report:

        report.write("PADDING ORACLE ATTACK REPORT\n")
        report.write("=" * 50 + "\n\n")

        report.write("Attack: AES-CBC Padding Oracle Attack\n")
        report.write("Padding Scheme: PKCS#7\n")
        report.write("Block Size: 16 bytes\n\n")

        report.write("Recovered Plaintext:\n")
        report.write(plaintext.decode("utf-8") + "\n\n")

        report.write(
            "Total Oracle Queries: "
            + str(query_count)
            + "\n"
        )

        report.write("Attack Status: Successful\n")

    print("\nReport saved to:", report_path)


# ============================================================
# PART 6: MAIN PROGRAM
# ============================================================

def main():

    print("=" * 60)
    print("          AES-CBC PADDING ORACLE ATTACK")
    print("=" * 60)

    # Secret key belongs to the simulated server.

    secret_key = get_random_bytes(16)

    secret_message = (
        b"Padding oracle attacks demonstrate why CBC padding "
        b"validation must be authenticated securely."
    )

    # Encrypt plaintext.

    iv, ciphertext = encrypt(secret_message, secret_key)

    print("\n[+] Original ciphertext information")

    print("IV         :", iv.hex())
    print("Ciphertext :", ciphertext.hex())

    # Create padding oracle.

    oracle = PaddingOracle(secret_key)

    print("\n[+] Padding oracle created.")
    print("[+] AES key is hidden from the attack.")

    # Perform attack.

    print("\n[+] Starting Padding Oracle Attack...")

    recovered_plaintext = padding_oracle_attack(
        iv,
        ciphertext,
        oracle
    )

    # Verify result against original message.
    # This verification is performed only after recovery.

    if recovered_plaintext != secret_message:

        raise RuntimeError("Recovered plaintext does not match!")

    print("\n" + "=" * 60)
    print("                 ATTACK COMPLETE")
    print("=" * 60)

    print("\nOriginal Plaintext:")
    print(secret_message.decode("utf-8"))

    print("\nRecovered Plaintext:")
    print(recovered_plaintext.decode("utf-8"))

    print("\nPlaintext Verification: SUCCESS")

    print("\nTotal Oracle Queries:")
    print(oracle.query_count)

    print("\nAES key was NOT supplied to the attack.")

    # Save report.

    save_report(
        recovered_plaintext,
        oracle.query_count
    )


if __name__ == "__main__":
    main()

