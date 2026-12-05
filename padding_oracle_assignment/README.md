
# Padding Oracle Attack

## Aim
To implement and demonstrate a Padding Oracle Attack
against AES-CBC encryption using PKCS#7 padding.

## Objectives
- Understand AES-CBC encryption.
- Implement PKCS#7 padding and unpadding.
- Create a simulated padding oracle.
- Recover plaintext using oracle responses.
- Count the total oracle queries.
- Understand security measures against padding oracle attacks.

## Technologies Used
- Python 3
- PyCryptodome
- AES-CBC
- PKCS#7 Padding

## Program Features
1. AES-CBC encryption.
2. PKCS#7 padding validation.
3. Simulated padding oracle.
4. Plaintext recovery.
5. Oracle query counting.
6. Automatic report generation.

## How to Run

Activate the virtual environment:

```bash
source padding_oracle_assignment/venv/bin/activate
```

Run:

```bash
python padding_oracle_assignment/padding_oracle_assignment.py
```

## Output

The recovered plaintext and oracle query count
are saved in:

`outputs/padding_oracle_report.txt`

## Result

The Padding Oracle Attack was successfully demonstrated.
The original plaintext was recovered without providing
the AES key to the attack function.

## Security Recommendations
- Use authenticated encryption such as AES-GCM.
- Authenticate ciphertext before decryption.
- Avoid distinguishable padding error responses.
- Use secure cryptographic libraries.
