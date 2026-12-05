# Operating-System Random-Number Generation

## Objective
Evaluate operating-system random-number generation mechanisms.

## Implementations
- Linux /dev/urandom
- OpenSSL rand
- Windows .NET RandomNumberGenerator

## Data Size
1 MiB per generator.

## Analysis
- Byte frequency
- Bit frequency
- Repeated patterns
- Serial correlation
- Chi-square test
- Monobit test
- Runs test

## Results
Analysis results and graphs are saved in:
../../outputs/crypto_randomness/

## Windows
The C# implementation is provided in windows/Program.cs.
Actual Windows execution requires a Windows machine.

## Conclusion
Statistical tests help identify patterns but do not prove
cryptographic security.
