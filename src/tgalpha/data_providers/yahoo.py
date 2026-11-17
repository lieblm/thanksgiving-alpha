from datetime import date
from pathlib import Path
from typing import Optional
import polars as pl
import pandas as pd
import yfinance as yf

from .base import PriceProvider


class YahooProvider(PriceProvider):
    """Yahoo Finance data provider implementation with optional Parquet caching."""

    def __init__(self, cache_dir: Optional[Path] = None, use_cache: bool = False) -> None:
        self.cache_dir = cache_dir
        self.use_cache = use_cache and cache_dir is not None

    def _cache_path(self, symbol: str, start: date, end: date) -> Optional[Path]:
        if not self.use_cache or self.cache_dir is None:
            return None
        safe_symbol = symbol.replace("/", "_")
        return self.cache_dir / f"{safe_symbol}_{start.isoformat()}_{end.isoformat()}.parquet"

    def _find_covering_cache(self, symbol: str, start: date, end: date) -> Optional[pl.DataFrame]:
        if not self.use_cache or self.cache_dir is None or not self.cache_dir.exists():
            return None
        safe_symbol = symbol.replace("/", "_")
        prefix = f"{safe_symbol}_"
        for path in self.cache_dir.glob(f"{safe_symbol}_*.parquet"):
            stem = path.stem
            if not stem.startswith(prefix):
                continue
            rest = stem[len(prefix) :]
            parts = rest.split("_")
            if len(parts) != 2:
                continue
            try:
                c_start = date.fromisoformat(parts[0])
                c_end = date.fromisoformat(parts[1])
            except ValueError:
                continue
            if c_start <= start and c_end >= end:
                try:
                    df = pl.read_parquet(path)
                    return df.filter(
                        (pl.col("Date").cast(pl.Date) >= start)
                        & (pl.col("Date").cast(pl.Date) < end)
                    )
                except Exception:
                    continue
        return None

    def get_ohlc(self, symbol: str, start: date, end: date) -> pl.DataFrame:
        """Download OHLC data from Yahoo Finance (or read from cache if enabled).

        Args:
            symbol: Stock ticker symbol
            start: Start date for data download
            end: End date for data download

        Returns:
            Polars DataFrame with columns: Date, Open, Close
        """
        cache_path = self._cache_path(symbol, start, end)
        if cache_path is not None and cache_path.exists():
            try:
                return pl.read_parquet(cache_path)
            except Exception:
                pass

        covered = self._find_covering_cache(symbol, start, end)
        if covered is not None and not covered.is_empty():
            return covered

        try:
            data = yf.download(symbol, start=start, end=end, progress=False, auto_adjust=True)

            if data.empty:
                return pl.DataFrame(
                    schema={"Date": pl.Datetime, "Open": pl.Float64, "Close": pl.Float64}
                )

            # Reset index to make Date a column and select needed columns
            data_reset = data.reset_index()

            # Handle potential multi-index columns from yfinance
            if isinstance(data_reset.columns, pd.MultiIndex):
                data_reset.columns = data_reset.columns.get_level_values(0)

            if "Date" not in data_reset.columns and "index" in data_reset.columns:
                data_reset = data_reset.rename(columns={"index": "Date"})

            # Select only the columns we need and normalize timezone-naive Date
            result_df = data_reset[["Date", "Open", "Close"]].copy()
            result_df["Date"] = pd.to_datetime(result_df["Date"]).dt.tz_localize(None)

            pl_df = pl.from_pandas(result_df)
            if cache_path is not None and not pl_df.is_empty():
                cache_path.parent.mkdir(parents=True, exist_ok=True)
                pl_df.write_parquet(cache_path)

            return pl_df
        except Exception:
            # Return empty DataFrame on any error
            return pl.DataFrame(
                schema={"Date": pl.Datetime, "Open": pl.Float64, "Close": pl.Float64}
            )
