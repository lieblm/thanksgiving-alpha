from typing import List, Tuple
from tgalpha.coverage import compute_coverage_by_year


def test_coverage_uses_explicit_universe_size() -> None:
    """Test completeness is computed against universe_size when supplied."""
    rows: List[Tuple[str, int, float]] = [
        ("AAPL", 2024, 0.02),
        ("MSFT", 2024, 0.01),
    ]
    cov = compute_coverage_by_year(rows, 2024, 2024, universe_size=4)
    assert cov["n_stocks"].item() == 2
    assert cov["pct_complete"].item() == 50.0


def test_coverage_falls_back_to_observed_symbols() -> None:
    """Test fallback to observed unique symbol count when universe_size omitted."""
    rows: List[Tuple[str, int, float]] = [
        ("AAPL", 2024, 0.02),
        ("MSFT", 2024, 0.01),
        ("AAPL", 2024, 0.02),  # duplicate should not inflate count
    ]
    cov = compute_coverage_by_year(rows, 2024, 2024)
    assert cov["n_stocks"].item() == 2
    assert cov["pct_complete"].item() == 100.0
