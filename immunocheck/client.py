"""ImmunoCheck API client.

Usage:
    from immunocheck import analyze

    result = analyze("QVQLVESGGGLVQPGG...")
    print(result["overall_risk"])        # LOW / MODERATE / HIGH
    print(result["risk_score"])          # 0-10
    print(result["humanization"])        # humanization details
    print(result["developability"])      # developability profile
"""

from __future__ import annotations

import requests
from typing import Optional


API_URL = "https://api.jfinnova.es/api/v1/immunocheck"


class ImmunoCheck:
    """Client for the ImmunoCheck API.

    Args:
        base_url: Override the default API URL.
        timeout: Request timeout in seconds (default: 120).
    """

    def __init__(
        self,
        base_url: str = API_URL,
        timeout: int = 120,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session = requests.Session()
        self._session.headers.update({"Content-Type": "application/json"})

    def analyze(
        self,
        sequence: str,
        format: str = "VHH",
        include_epitopes: bool = False,
    ) -> dict:
        """Analyze a protein sequence for immunogenicity and developability.

        Args:
            sequence: Amino acid sequence (50-500 aa, standard letters only).
            format: Sequence format — VHH, VH, scFv, or mAb_VH.
            include_epitopes: If True, run MHC-II epitope prediction (slower).

        Returns:
            dict with keys: overall_risk, risk_score, humanization,
            developability, and optionally epitopes.

        Raises:
            requests.HTTPError: On API errors (429 = rate limited, etc.)
            ValueError: On invalid input.
        """
        seq = sequence.replace(" ", "").replace("\n", "").upper()

        if len(seq) < 50 or len(seq) > 500:
            raise ValueError(f"Sequence must be 50-500 aa, got {len(seq)}")

        valid = set("ACDEFGHIKLMNPQRSTVWY")
        invalid = set(seq) - valid
        if invalid:
            raise ValueError(f"Invalid amino acid characters: {invalid}")

        payload = {
            "sequence": seq,
            "format": format,
            "include_epitopes": include_epitopes,
        }

        response = self._session.post(
            self.base_url,
            json=payload,
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def health(self) -> dict:
        """Check API health status."""
        url = self.base_url.replace("/api/v1/immunocheck", "/health")
        response = self._session.get(url, timeout=10)
        response.raise_for_status()
        return response.json()


# ── Convenience function ────────────────────────────────────────────

_default_client: Optional[ImmunoCheck] = None


def analyze(
    sequence: str,
    format: str = "VHH",
    include_epitopes: bool = False,
) -> dict:
    """Analyze a sequence using the default client.

    Quick usage:
        >>> from immunocheck import analyze
        >>> result = analyze("QVQLVESGGGLVQPGG...")
        >>> print(result["overall_risk"])
    """
    global _default_client
    if _default_client is None:
        _default_client = ImmunoCheck()
    return _default_client.analyze(sequence, format, include_epitopes)
