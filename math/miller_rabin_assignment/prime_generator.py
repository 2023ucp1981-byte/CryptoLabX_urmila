
import secrets
import time
import json
from datetime import datetime

# Assignment configuration
BITS = 512

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


# Step 1: Decompose n-1 into d * 2^s
def decompose(n):
    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    return d, s


# Step 2: Perform one Miller-Rabin round
def miller_rabin(n, base):

    if n < 2:
        return False

    if n in (2, 3):
        return True

    if n % 2 == 0:
        return False

    d, s = decompose(n)

    x = pow(base, d, n)

    if x == 1 or x == n - 1:
        return True

    for _ in range(s - 1):
        x = pow(x, 2, n)

        if x == n - 1:
            return True

    return False


# Step 3: Test candidate using multiple bases
def is_probable_prime(n):

    for p in SMALL_PRIMES:
        if n == p:
            return True, 0

        if n % p == 0:
            return False, 0

    rounds = 0

    for base in BASES:
        rounds += 1

        if not miller_rabin(n, base):
            return False, rounds

    return True, rounds


# Step 4: Generate random odd candidate of exact bit length
def generate_candidate(bits):

    candidate = secrets.randbits(bits)

    # Set most significant bit
    candidate |= (1 << (bits - 1))

    # Make number odd
    candidate |= 1

    return candidate


# Step 5: Generate probable prime
def generate_prime(bits):

    start = time.perf_counter()

    candidates_tested = 0
    total_rounds = 0

    while True:

        candidate = generate_candidate(bits)

        candidates_tested += 1

        result, rounds = is_probable_prime(candidate)

        total_rounds += rounds

        if result:

            elapsed = time.perf_counter() - start

            return {
                "prime": candidate,
                "bits": candidate.bit_length(),
                "candidates_tested": candidates_tested,
                "final_rounds": rounds,
                "total_rounds": total_rounds,
                "execution_time": round(elapsed, 6)
            }


# Step 6: Main program
def main():

    print("=" * 55)
    print("MILLER-RABIN CRYPTOGRAPHIC PRIME GENERATION")
    print("=" * 55)

    print("\nAssigned bit length:", BITS)
    print("Miller-Rabin bases:", BASES)

    print("\nGenerating prime candidate...")

    result = generate_prime(BITS)

    prime = result["prime"]

    print("\nPRIME GENERATION SUCCESSFUL")

    print("\nGenerated Prime:")
    print(prime)

    print("\nActual Bit Length:", result["bits"])
    print("Candidates Tested:", result["candidates_tested"])
    print("Final Candidate Rounds:", result["final_rounds"])
    print("Total Miller-Rabin Rounds:", result["total_rounds"])
    print("Execution Time:", result["execution_time"], "seconds")

    # Independent verification
    try:
        from sympy import isprime

        verified = isprime(prime)

        print("\nIndependent SymPy Verification:", verified)

    except ImportError:
        verified = None
        print("\nSymPy not installed. Independent verification pending.")

    # Prepare experimental results
    report = {
        "assigned_bit_length": BITS,
        "generated_prime": str(prime),
        "actual_bit_length": result["bits"],
        "candidates_tested": result["candidates_tested"],
        "miller_rabin_bases": list(BASES),
        "final_candidate_rounds": result["final_rounds"],
        "total_miller_rabin_rounds": result["total_rounds"],
        "execution_time_seconds": result["execution_time"],
        "independent_verification": verified,
        "generated_at": datetime.now().isoformat()
    }

    with open("../../outputs/miller_rabin/results.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nResults saved successfully!")
    print("=" * 55)


if __name__ == "__main__":
    main()
