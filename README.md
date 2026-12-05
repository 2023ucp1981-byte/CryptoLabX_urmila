# CryptoLabX

## Week 1 - Project Foundation

CryptoLabX is a modular cryptanalysis toolkit being developed as part of the
cryptography coursework. The project will gradually be extended with
classical cryptography, cryptanalysis attacks, mathematical utilities,
modern cryptography and data analysis modules.

Week 1 focuses only on establishing the software project foundation.
No cryptographic algorithms are implemented in this version.

---

## Learning Outcomes

The Week 1 project demonstrates:

- Professional software project organization
- Git and GitHub version control
- Modular project structure
- Command-line interface development
- Basic file handling
- Text file analysis
- Logging
- Project documentation

---

## Team Members

| Name | Roll Number | Role |
|------|-------------|------|
| Member 1 | XXXXX | Project Development |
| Member 2 | XXXXX | Testing and Documentation |
| Member 3 | XXXXX | Git and Dataset Management |

> Replace the sample information above with the actual group members.

---

## Project Structure

```text
CryptoLabX_GroupXX/
│
├── classical/       # Future classical cipher implementations
├── attacks/         # Future cryptanalysis attacks
├── math/            # Mathematical and statistical utilities
├── modern/          # Future modern cryptography modules
├── analysis/        # Data and text analysis modules
├── datasets/        # Input text datasets
├── outputs/         # Generated reports and log files
├── docs/            # Project documentation
├── tests/           # Future test cases
├── utils/           # Reusable utility functions
│
├── main.py          # Main command-line interface
├── README.md        # Project documentation
└── requirements.txt  # Python dependencies


---

## Padding Oracle Attack

**Location:** `padding_oracle_assignment/`

### Features
- AES-CBC encryption
- PKCS#7 padding and validation
- Padding oracle simulation
- Plaintext recovery
- Oracle query counting
- Automatic report generation

### Execution

```bash
python padding_oracle_assignment/padding_oracle_assignment.py
