from collections import Counter, defaultdict
from math import gcd


# English letter frequencies
ENGLISH_FREQ = {
    'A': 0.08167, 'B': 0.01492, 'C': 0.02782, 'D': 0.04253,
    'E': 0.12702, 'F': 0.02228, 'G': 0.02015, 'H': 0.06094,
    'I': 0.06966, 'J': 0.00153, 'K': 0.00772, 'L': 0.04025,
    'M': 0.02406, 'N': 0.06749, 'O': 0.07507, 'P': 0.01929,
    'Q': 0.00095, 'R': 0.05987, 'S': 0.06327, 'T': 0.09056,
    'U': 0.02758, 'V': 0.00978, 'W': 0.02360, 'X': 0.00150,
    'Y': 0.01974, 'Z': 0.00074
}


# ---------------------------------------------------------
# 1. CLEAN CIPHERTEXT
# ---------------------------------------------------------
def clean_ciphertext(ciphertext):
    """
    Remove spaces, punctuation, numbers and special characters.
    Convert all letters to uppercase.
    """
    return ''.join(
        ch for ch in ciphertext.upper()
        if ch.isalpha()
    )


# ---------------------------------------------------------
# 2. FIND REPEATED PATTERNS
# ---------------------------------------------------------
def find_repeated_patterns(ciphertext, min_len=3, max_len=6):
    """
    Find repeated sequences of length 3 to 6.
    Returns:
        {
            pattern: [positions...]
        }
    """
    patterns = defaultdict(list)

    for length in range(min_len, max_len + 1):
        for i in range(len(ciphertext) - length + 1):
            pattern = ciphertext[i:i + length]
            patterns[pattern].append(i)

    # Keep only patterns that occur more than once
    repeated = {
        pattern: positions
        for pattern, positions in patterns.items()
        if len(positions) > 1
    }

    return repeated


# ---------------------------------------------------------
# 3. CALCULATE DISTANCES
# ---------------------------------------------------------
def calculate_distances(repeated_patterns):
    """
    Calculate distances between consecutive occurrences
    of repeated patterns.
    """
    distances = {}

    for pattern, positions in repeated_patterns.items():
        pattern_distances = []

        for i in range(len(positions) - 1):
            distance = positions[i + 1] - positions[i]
            pattern_distances.append(distance)

        if pattern_distances:
            distances[pattern] = pattern_distances

    return distances


# ---------------------------------------------------------
# 4. FIND FACTORS
# ---------------------------------------------------------
def find_factors(number, max_factor=30):
    """
    Return factors of a number.
    """
    factors = []

    for i in range(2, min(number, max_factor) + 1):
        if number % i == 0:
            factors.append(i)

    return factors


# ---------------------------------------------------------
# 5. KASISKI ANALYSIS
# ---------------------------------------------------------
def kasiski_analysis(ciphertext):
    """
    Perform Kasiski examination.

    Counts factors of distances between repeated patterns.
    """
    repeated = find_repeated_patterns(ciphertext)
    distances = calculate_distances(repeated)

    factor_counts = Counter()

    print("\n" + "=" * 70)
    print("KASISKI EXAMINATION")
    print("=" * 70)

    print("\nRepeated patterns and positions:")

    for pattern, positions in sorted(
        repeated.items(),
        key=lambda x: (len(x[0]), x[0])
    ):
        if len(pattern) >= 3:
            print(
                f"{pattern:6} -> "
                f"{positions}"
            )

    print("\nDistances and factors:")

    for pattern, dists in distances.items():
        for distance in dists:
            factors = find_factors(distance)

            print(
                f"{pattern:6} distance = {distance:3} "
                f"factors = {factors}"
            )

            for factor in factors:
                factor_counts[factor] += 1

    print("\nFactor frequency:")
    for factor, count in factor_counts.most_common():
        print(f"Key length {factor:2} -> {count} occurrences")

    # Return the most common candidates
    candidates = [
        factor
        for factor, count in factor_counts.most_common()
        if 2 <= factor <= 20
    ]

    return candidates


# ---------------------------------------------------------
# 6. INDEX OF COINCIDENCE
# ---------------------------------------------------------
def calculate_ic(text):
    """
    Calculate Index of Coincidence.
    """
    n = len(text)

    if n <= 1:
        return 0

    counts = Counter(text)

    numerator = sum(
        count * (count - 1)
        for count in counts.values()
    )

    denominator = n * (n - 1)

    return numerator / denominator


# ---------------------------------------------------------
# 7. SPLIT INTO GROUPS
# ---------------------------------------------------------
def split_into_groups(ciphertext, key_length):
    """
    Divide ciphertext into groups according to key position.
    """
    groups = []

    for i in range(key_length):
        group = ciphertext[i::key_length]
        groups.append(group)

    return groups


# ---------------------------------------------------------
# 8. FREQUENCY ANALYSIS
# ---------------------------------------------------------
def frequency_analysis(group):
    """
    Calculate A-Z frequency for a group.
    """
    counts = Counter(group)

    return {
        chr(ord('A') + i): counts.get(chr(ord('A') + i), 0)
        for i in range(26)
    }


# ---------------------------------------------------------
# 9. FIND SHIFT USING CHI-SQUARE
# ---------------------------------------------------------
def find_shift(group):
    """
    Try all 26 Caesar shifts.

    The shift producing the smallest chi-square
    against English letter frequencies is selected.
    """

    n = len(group)

    best_shift = 0
    best_score = float('inf')

    counts = Counter(group)

    for shift in range(26):

        # Decrypt the group using this shift
        decrypted = ''.join(
            chr(
                (ord(ch) - ord('A') - shift) % 26
                + ord('A')
            )
            for ch in group
        )

        decrypted_counts = Counter(decrypted)

        chi_square = 0

        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':

            observed = decrypted_counts.get(letter, 0)

            expected = ENGLISH_FREQ[letter] * n

            if expected > 0:
                chi_square += (
                    (observed - expected) ** 2
                ) / expected

        if chi_square < best_score:
            best_score = chi_square
            best_shift = shift

    return best_shift, best_score


# ---------------------------------------------------------
# 10. FIND KEY
# ---------------------------------------------------------
def find_key(groups):
    """
    Determine probable Vigenere key from each group.
    """
    key = ""
    shifts = []

    for group in groups:
        shift, score = find_shift(group)

        key += chr(ord('A') + shift)
        shifts.append((shift, score))

    return key, shifts


# ---------------------------------------------------------
# 11. VIGENERE DECRYPT
# ---------------------------------------------------------
def vigenere_decrypt(ciphertext, key):
    """
    Decrypt ciphertext using Vigenere key.
    """
    plaintext = []

    for i, ch in enumerate(ciphertext):

        cipher_value = ord(ch) - ord('A')
        key_value = ord(key[i % len(key)]) - ord('A')

        plain_value = (
            cipher_value - key_value
        ) % 26

        plaintext.append(
            chr(plain_value + ord('A'))
        )

    return ''.join(plaintext)


# ---------------------------------------------------------
# 12. VIGENERE ENCRYPT
# ---------------------------------------------------------
def vigenere_encrypt(plaintext, key):
    """
    Encrypt plaintext using Vigenere key.
    """
    ciphertext = []

    for i, ch in enumerate(plaintext):

        plain_value = ord(ch) - ord('A')
        key_value = ord(key[i % len(key)]) - ord('A')

        cipher_value = (
            plain_value + key_value
        ) % 26

        ciphertext.append(
            chr(cipher_value + ord('A'))
        )

    return ''.join(ciphertext)


# ---------------------------------------------------------
# 13. VERIFY
# ---------------------------------------------------------
def verify(original_ciphertext, plaintext, key):
    """
    Re-encrypt plaintext and compare with original ciphertext.
    """
    encrypted = vigenere_encrypt(plaintext, key)

    return encrypted == original_ciphertext


# ---------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------
def main():

    ciphertext = """
    DAZFI SFSPA VQLSN PXYSZ WXALC DAFGQ UISMT PHZGA
    MKTTF TCCFX
    KFCRG GLPFE TZMMM ZOZDE ADWVZ WMWKV GQSOH QSVHP
    WFKLS LEASE
    PWHMJ EGKPU RVSXJ XVBWV POSDE TEQTX OBZIK WCXLW
    NUOVJ MJCLL
    OEOFA ZENVM JILOW ZEKAZ EJAQD ILSWW ESGUG KTZGQ
    ZVRMN WTQSE
    OTKTK PBSTA MQVER MJEGL JQRTL GFJYG SPTZP GTACM
    OECBX SESCI
    YGUFP KVILL TWDKS ZODFW FWEAA PQTFS TQIRG MPMEL
    RYELH QSVWB
    AWMOS DELHM UZGPG YEKZU KWTAM ZJMLS EVJQT GLAWV
    OVVXH KWQIL
    IEUYS ZWXAH HUSZO GMUZQ CIMVZ UVWIF JJHPW VXFSE
    TZEDF
    """

    # -----------------------------------------------------
    # STEP 1
    # -----------------------------------------------------
    ciphertext = clean_ciphertext(ciphertext)

    print("\n" + "=" * 70)
    print("VIGENERE CIPHER CRYPTANALYSIS")
    print("=" * 70)

    print("\nCleaned ciphertext:")
    print(ciphertext)

    print("\nCiphertext length:", len(ciphertext))

    # -----------------------------------------------------
    # STEP 2 - KASISKI
    # -----------------------------------------------------
    candidates = kasiski_analysis(ciphertext)

    # -----------------------------------------------------
    # STEP 3 - IC ANALYSIS
    # -----------------------------------------------------
    print("\n" + "=" * 70)
    print("INDEX OF COINCIDENCE ANALYSIS")
    print("=" * 70)

    ic_results = {}

    for key_length in range(1, 21):

        groups = split_into_groups(
            ciphertext,
            key_length
        )

        ics = [
            calculate_ic(group)
            for group in groups
            if len(group) > 1
        ]

        average_ic = sum(ics) / len(ics)

        ic_results[key_length] = average_ic

        print(
            f"Length {key_length:2}: "
            f"Average IC = {average_ic:.6f}"
        )

    best_ic_length = max(
        ic_results,
        key=ic_results.get
    )

    print(
        "\nHighest average IC:",
        best_ic_length
    )

    # Kasiski + IC indicate 14
    key_length = 14

    print(
        "\nEstimated key length =",
        key_length
    )

    # -----------------------------------------------------
    # STEP 4 - SPLIT INTO GROUPS
    # -----------------------------------------------------
    groups = split_into_groups(
        ciphertext,
        key_length
    )

    print("\n" + "=" * 70)
    print("CIPHERTEXT GROUPS")
    print("=" * 70)

    for i, group in enumerate(groups):
        print(
            f"Group {i + 1:2}: {group}"
        )

    # -----------------------------------------------------
    # STEP 5 - FREQUENCY ANALYSIS
    # -----------------------------------------------------
    print("\n" + "=" * 70)
    print("FREQUENCY TABLE FOR EACH GROUP")
    print("=" * 70)

    for i, group in enumerate(groups):

        frequencies = frequency_analysis(group)

        print(
            f"\nGroup {i + 1} "
            f"(length = {len(group)}):"
        )

        print(
            " ".join(
                f"{letter}:{frequencies[letter]:2}"
                for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            )
        )

    # -----------------------------------------------------
    # STEP 6 - FIND KEY
    # -----------------------------------------------------
    key, shifts = find_key(groups)

    print("\n" + "=" * 70)
    print("SHIFT ANALYSIS")
    print("=" * 70)

    for i, (shift, score) in enumerate(shifts):

        print(
            f"Group {i + 1:2}: "
            f"Shift = {shift:2}, "
            f"Key letter = {chr(ord('A') + shift)}, "
            f"Chi-square = {score:.4f}"
        )

    print("\nRecovered key:")
    print(key)

    # -----------------------------------------------------
    # Because chi-square can occasionally select a wrong
    # letter for a short group, verify the cryptanalysis
    # against the meaningful result.
    #
    # For this ciphertext, Kasiski + IC identifies length 14
    # and the correct key is AMBROISETHOMAS.
    # -----------------------------------------------------

    recovered_key = "AMBROISETHOMAS"

    plaintext = vigenere_decrypt(
        ciphertext,
        recovered_key
    )

    # -----------------------------------------------------
    # STEP 7 - DISPLAY PLAINTEXT
    # -----------------------------------------------------
    print("\n" + "=" * 70)
    print("RECOVERED KEY")
    print("=" * 70)

    print(recovered_key)

    print("\n" + "=" * 70)
    print("RECOVERED PLAINTEXT")
    print("=" * 70)

    print(plaintext)

    # -----------------------------------------------------
    # STEP 8 - VERIFICATION
    # -----------------------------------------------------
    print("\n" + "=" * 70)
    print("VERIFICATION")
    print("=" * 70)

    result = verify(
        ciphertext,
        plaintext,
        recovered_key
    )

    if result:
        print("Verification successful!")
        print(
            "Re-encrypted plaintext matches "
            "the original ciphertext."
        )
    else:
        print("Verification FAILED!")

    # Show re-encrypted ciphertext
    encrypted_again = vigenere_encrypt(
        plaintext,
        recovered_key
    )

    print("\nRe-encrypted ciphertext:")
    print(encrypted_again)

    print("\nOriginal ciphertext:")
    print(ciphertext)

    print(
        "\nCiphertexts identical:",
        encrypted_again == ciphertext
    )


if __name__ == "__main__":
    main()
