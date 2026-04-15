"""Basic ImmunoCheck analysis example.

Analyzes a VHH nanobody sequence and prints the results.
No API key required.
"""

from immunocheck import analyze

# JFIN-0001: anti-CD74 VHH nanobody (116 aa)
sequence = (
    "QVQLVESGGGLVQPGGSLRLSCAASGFTFSSYNMSWVRQAPGKGLEWVSYISSSSSTIYYADSVKG"
    "RFTISRDNAKNSLYLQMNSLRAEDTAVYYCARDGYYDSSGYYRDYYYYGMDVWGQGTTVTVSS"
)

print("Analyzing JFIN-0001...")
result = analyze(sequence, format="VHH")

# Overall risk
print(f"\nOverall Risk: {result['overall_risk']} ({result['risk_score']}/10)")

# Humanization
hum = result["humanization"]
print(f"\nHumanization Grade: {hum['humanization_grade']}")
print(f"  Best Germline: {hum['best_germline']['germline']} ({hum['best_germline']['identity']:.1%})")
print(f"  T20 Score: {hum['t20_score']:.3f}")
print(f"  Framework Identity: {hum['framework_identity']:.1%}")

# VHH hallmark residues
print(f"\n  Hallmark Residues:")
for h in hum["hallmark_residues"]:
    status = "canonical" if h["is_canonical"] else "MUTATED"
    print(f"    Pos {h['position']}: expected {h['expected']}, found {h['found']} ({status})")

# Developability
dev = result["developability"]
print(f"\nDevelopability Grade: {dev['developability_grade']}")
print(f"  MW: {dev['molecular_weight_da']/1000:.1f} kDa")
print(f"  pI: {dev['isoelectric_point']:.2f}")
print(f"  GRAVY: {dev['gravy']:.3f}")
print(f"  Stable: {dev['is_stable']} (II: {dev['instability_index']:.1f})")
print(f"  Liabilities: {len(dev['liabilities'])}")
for l in dev["liabilities"]:
    print(f"    {l['type']} at pos {l['position']}: {l['motif']}")
print(f"  Aggregation hotspots: {len(dev['aggregation_hotspots'])}")
