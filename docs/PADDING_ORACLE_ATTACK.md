
# Padding Oracle Attack - Documentation

## 1. Introduction

A Padding Oracle Attack is a cryptographic attack
that targets systems using CBC mode encryption with
padding.

It exploits information leaked by a server about
whether decrypted ciphertext contains valid padding.

## 2. AES-CBC Encryption

AES is a symmetric encryption algorithm.

CBC stands for Cipher Block Chaining.

Each plaintext block is XORed with the previous
ciphertext block before encryption.

Encryption:

C[i] = AES_Encrypt(P[i] XOR C[i-1])

Decryption:

P[i] = AES_Decrypt(C[i]) XOR C[i-1]

For the first block, an Initialization Vector (IV)
is used.

## 3. PKCS#7 Padding

AES processes data in blocks of 16 bytes.

If the plaintext does not completely fill the last
block, additional padding bytes are added.

For example, if 3 bytes are required, three bytes
with value 03 are appended.

## 4. Padding Oracle

A padding oracle is a function that indicates whether
the decrypted ciphertext has valid PKCS#7 padding.

It returns:

- True: Valid padding.
- False: Invalid padding.

The assignment implements a simulated oracle using
AES-CBC decryption.

## 5. Working of the Attack

1. Generate an AES key and initialization vector.
2. Encrypt the original plaintext.
3. Create a simulated padding oracle.
4. Provide the ciphertext and oracle to the attack.
5. Recover plaintext bytes using oracle responses.
6. Process ciphertext blocks.
7. Remove PKCS#7 padding.
8. Verify the recovered plaintext.
9. Count oracle queries.

The attack function does not receive the AES key.

## 6. Experimental Results

The program successfully recovered the original
plaintext.

Observed oracle queries in one execution:

12,549

The query count can change between executions
because the encryption key and IV are randomly generated.

## 7. Security Recommendations

- Prefer authenticated encryption such as AES-GCM.
- Authenticate encrypted data before accepting it.
- Avoid exposing different padding error responses.
- Use secure cryptographic implementations.
- Follow modern encryption standards.

## 8. Conclusion

The experiment demonstrates how information leaked
through padding validation can compromise the
confidentiality of AES-CBC encrypted data.

It also highlights the importance of authenticated
encryption and secure error handling.
