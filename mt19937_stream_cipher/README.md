
# MT19937 Stream Cipher Lab

## Project Overview

This project demonstrates an educational stream cipher using the MT19937 pseudo-random number generator.

## Features

- MT19937 random number generation
- XOR-based stream encryption
- Decryption demonstration
- Toy seed verification
- Predictable random token demonstration
- Secure token generation using Python secrets

## Project Structure

```text
mt19937_stream_cipher/
├── main.py
├── mt19937.py
├── stream_cipher.py
├── seed_recovery.py
├── token_demo.py
├── README.md
├── requirements.txt
├── tests/
└── outputs/
```

## Requirements

- Python 3
- No external packages required

## Execution

Run:

```bash
python3 main.py
```

## Testing

```bash
python3 -m unittest discover -s tests -v
```

## Security Notes

MT19937 is not cryptographically secure.

Do not use this educational cipher for real-world encryption.

Use Python's secrets module for security-sensitive random tokens.
