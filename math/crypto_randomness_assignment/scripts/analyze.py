
from pathlib import Path
from collections import Counter
import json
import math
import csv

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chisquare

BASE = Path(__file__).resolve().parents[1]
OUT = BASE.parent.parent / "outputs" / "crypto_randomness"
OUT.mkdir(parents=True, exist_ok=True)

FILES = {
    "Linux /dev/urandom": BASE / "data" / "linux_urandom.bin",
    "OpenSSL rand": BASE / "data" / "openssl_rand.bin",
}


def monobit_test(bits):
    n = len(bits)
    ones = int(np.sum(bits))
    zeros = n - ones
    statistic = abs(ones - n / 2)
    p_value = math.erfc(statistic / math.sqrt(2 * n))

    return {
        "ones": ones,
        "zeros": zeros,
        "p_value": p_value
    }


def runs_test(bits):
    n = len(bits)
    proportion = float(np.mean(bits))

    if abs(proportion - 0.5) >= 2 / math.sqrt(n):
        return {
            "runs": None,
            "p_value": 0.0,
            "note": "Test precondition not satisfied"
        }

    runs = 1 + int(np.sum(bits[1:] != bits[:-1]))

    expected = 2 * n * proportion * (1 - proportion)
    denominator = (
        2 * math.sqrt(2 * n)
        * proportion * (1 - proportion)
    )

    p_value = math.erfc(abs(runs - expected) / denominator)

    return {
        "runs": runs,
        "expected_runs": expected,
        "p_value": p_value
    }


def analyze(name, path):
    data = path.read_bytes()

    if not data:
        raise ValueError(f"Empty file: {path}")

    arr = np.frombuffer(data, dtype=np.uint8)
    byte_counts = np.bincount(arr, minlength=256)
    bits = np.unpackbits(arr)

    expected = len(data) / 256
    chi_stat, chi_p = chisquare(byte_counts)

    x = arr[:-1].astype(np.float64)
    y = arr[1:].astype(np.float64)
    serial_corr = float(np.corrcoef(x, y)[0, 1])

    repeated_adjacent = int(np.sum(arr[1:] == arr[:-1]))

    blocks = Counter(
        data[i:i+4] for i in range(0, len(data)-3, 4)
    )

    common_block, common_count = blocks.most_common(1)[0]

    result = {
        "source": name,
        "file_size_bytes": len(data),
        "bit_length": len(bits),
        "byte_frequency_chi_square": float(chi_stat),
        "byte_frequency_p_value": float(chi_p),
        "ones": int(bits.sum()),
        "zeros": int(len(bits) - bits.sum()),
        "bit_ones_proportion": float(bits.mean()),
        "monobit_test": monobit_test(bits),
        "runs_test": runs_test(bits),
        "adjacent_byte_serial_correlation": serial_corr,
        "repeated_adjacent_bytes": repeated_adjacent,
        "distinct_aligned_4byte_blocks": len(blocks),
        "most_common_4byte_block": common_block.hex(),
        "most_common_4byte_block_count": common_count
    }

    csv_path = OUT / f"{path.stem}_byte_frequency.csv"

    with csv_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "byte_value", "frequency", "expected_frequency"
        ])

        for value, count in enumerate(byte_counts):
            writer.writerow([value, int(count), expected])

    plt.figure(figsize=(12, 4))
    plt.bar(range(256), byte_counts)
    plt.axhline(
        expected,
        linestyle="--",
        label="Expected frequency"
    )
    plt.xlabel("Byte value")
    plt.ylabel("Frequency")
    plt.title(f"Byte Frequency: {name}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / f"{path.stem}_byte_frequency.png")
    plt.close()

    plt.figure(figsize=(5, 4))
    plt.bar(
        ["Zeros", "Ones"],
        [result["zeros"], result["ones"]]
    )
    plt.title(f"Bit Distribution: {name}")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(OUT / f"{path.stem}_bit_frequency.png")
    plt.close()

    return result


all_results = []

for name, path in FILES.items():
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    print(f"\nAnalyzing {name}...")
    all_results.append(analyze(name, path))


json_path = OUT / "analysis_results.json"

json_path.write_text(
    json.dumps(all_results, indent=4)
)

print("\nANALYSIS COMPLETED")
print(json.dumps(all_results, indent=4))
print("\nResults saved at:", OUT)
