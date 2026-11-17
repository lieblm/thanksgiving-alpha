from pathlib import Path
from tgalpha.universe import (
    DJIA_DEFAULT,
    NASDAQ100_DEFAULT,
    SP500_DEFAULT,
    load_universe,
)


def test_default_universes_have_no_duplicates() -> None:
    """Ensure default index constituent lists contain only unique symbols."""
    assert len(DJIA_DEFAULT) == len(set(DJIA_DEFAULT)) == 30
    assert len(NASDAQ100_DEFAULT) == len(set(NASDAQ100_DEFAULT))
    assert len(SP500_DEFAULT) == len(set(SP500_DEFAULT))


def test_sp500_uses_yahoo_ticker_format_for_brk_b() -> None:
    """Ensure BRK-B is formatted for Yahoo Finance instead of BRK.B."""
    assert "BRK-B" in SP500_DEFAULT
    assert "BRK.B" not in SP500_DEFAULT


def test_load_universe_deduplicates_csv(tmp_path: Path) -> None:
    """Ensure load_universe preserves order while removing duplicates."""
    csv_file = tmp_path / "custom.csv"
    csv_file.write_text("symbol\nAAPL\nMSFT\nAAPL\nNVDA\n")
    loaded = load_universe(str(csv_file))
    assert loaded == ["AAPL", "MSFT", "NVDA"]
