"""Batch analysis of multiple sequences.

Demonstrates how to analyze several nanobodies and compare results.
Respects the rate limit (5 requests/minute).
"""

import time
from immunocheck import ImmunoCheck

# Initialize client
client = ImmunoCheck()

# Example VHH sequences
sequences = {
    "JFIN-0001 (anti-CD74)": "QVQLVESGGGLVQPGGSLRLSCAASGFTFSSYNMSWVRQAPGKGLEWVSYISSSSSTIYYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTAVYYCARDGYYDSSGYYRDYYYYGMDVWGQGTTVTVSS",
    "2Rs15d (anti-HER2)": "QVQLQESGGGLVQPGGSLRLSCAASGRTFSSYAMGWFRQAPGKEREFVAAINWSSGSTYYADSVKGRFTISRDNAKNTVYLQMNSLKPEDTAVYYCAADSTIYASYYECGHGLSTGGYDYWGQGTQVTVSS",
    "cAbGFP4 (anti-GFP)": "QVQLQESGGGLVQAGGSLRLSCAASGFPVNRYSMRWYRQAPGKEREWVAGMSSAGDRSSYEDSVKGRFTISRDDARNTVYLQMNSLKPEDTAVYYCNVNVGFEYWGQGTQVTVSS",
}

print("=" * 70)
print(f"{'Name':<25} {'Risk':<10} {'Score':>6} {'Hum':>5} {'Dev':>5} {'Liab':>5}")
print("=" * 70)

for name, seq in sequences.items():
    result = client.analyze(seq, format="VHH")

    risk = result["overall_risk"]
    score = result["risk_score"]
    hum_grade = result["humanization"]["humanization_grade"]
    dev_grade = result["developability"]["developability_grade"]
    liabilities = len(result["developability"]["liabilities"])

    print(f"{name:<25} {risk:<10} {score:>5.1f} {hum_grade:>5} {dev_grade:>5} {liabilities:>5}")

    # Respect rate limit
    time.sleep(13)  # ~5 requests per minute

print("=" * 70)
print("Done!")
