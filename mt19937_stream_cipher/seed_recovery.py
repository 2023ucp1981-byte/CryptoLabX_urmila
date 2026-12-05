def recover_seed(observed_seed, candidate_seeds):
    """
    Demonstration of seed verification
    against a small, explicitly supplied
    set of toy candidate seeds.
    """

    from stream_cipher import encrypt

    known_plaintext = b"AAAAAAAAAAAAAA"

    for seed in candidate_seeds:
        encrypted = encrypt(
            known_plaintext.decode("ascii"),
            seed
        )

        if encrypted == observed_seed:
            return seed

    return None


if __name__ == "__main__":
    print("Toy seed recovery demonstration")
    print("Use only locally generated test data.")
