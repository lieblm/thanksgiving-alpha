import typer
from pathlib import Path
from typing import Dict, List, Tuple
import numpy as np
import yaml
import pandas as pd

from .config import Config
from .universe import load_universe
from .data_providers.yahoo import YahooProvider
from .stats import holiday_window_dates, compute_return
from .stats_tests import wilcoxon_test, t_test
from .ranking import aggregate_per_symbol
from .report import export_tables
from .coverage import compute_coverage_by_year, format_coverage_table

app = typer.Typer()


def _print_portfolio_and_benchmarks(
    rows: List[Tuple[str, int, float]],
    window_dates: List[Tuple[int, pd.Timestamp, pd.Timestamp]],
    index_symbols: List[str],
    prov: YahooProvider,
    overall_start: pd.Timestamp,
    overall_end: pd.Timestamp,
) -> None:
    """Compute and display equal-weighted portfolio seasonality and benchmark alpha."""
    by_year: Dict[int, List[float]] = {}
    for _, year, ret in rows:
        by_year.setdefault(year, []).append(ret)

    port_years = sorted(by_year.keys())
    if not port_years:
        return

    port_annual = {y: float(np.mean(by_year[y])) for y in port_years}
    port_arr = np.array([port_annual[y] for y in port_years], dtype=float)
    port_med = float(np.median(port_arr))
    port_mean = float(np.mean(port_arr))
    port_wr = float(np.mean(port_arr > 0))
    _, port_pw = wilcoxon_test(port_arr, alternative="greater")
    _, port_pt = t_test(port_arr, alternative="greater")

    print("\nPortfolio / Index-Level Seasonality (Equal-Weighted Across Years):")
    print(
        f"  - Years: {len(port_arr)} | Median: {port_med * 100:+.2f}% | "
        f"Mean: {port_mean * 100:+.2f}% | Win Rate: {port_wr * 100:.1f}% | "
        f"Wilcoxon p: {port_pw:.4f} | t-test p: {port_pt:.4f}"
    )

    if not index_symbols:
        return

    print("\nBenchmark Comparison:")
    bench_maps: Dict[str, Dict[int, float]] = {}
    start_d = overall_start.date()
    end_d = overall_end.date()
    for bench in index_symbols:
        bench_df = prov.get_ohlc(bench, start_d, end_d)
        b_map: Dict[int, float] = {}
        for year, open_day, close_day in window_dates:
            r = compute_return(bench_df, open_day, close_day)
            if r is not None:
                b_map[year] = r
        if not b_map:
            print(f"  - {bench}: no data available")
            continue
        bench_maps[bench] = b_map
        b_arr = np.array([b_map[y] for y in sorted(b_map.keys())], dtype=float)
        b_med = float(np.median(b_arr))
        b_mean = float(np.mean(b_arr))
        b_wr = float(np.mean(b_arr > 0))
        _, b_pw = wilcoxon_test(b_arr, alternative="greater")
        print(
            f"  - {bench} (n={len(b_arr)}): Median: {b_med * 100:+.2f}% | "
            f"Mean: {b_mean * 100:+.2f}% | Win Rate: {b_wr * 100:.1f}% | "
            f"Wilcoxon p: {b_pw:.4f}"
        )

    primary = index_symbols[0]
    if primary in bench_maps:
        p_map = bench_maps[primary]
        matched_years = [y for y in port_years if y in p_map]
        if matched_years:
            excess = np.array([port_annual[y] - p_map[y] for y in matched_years], dtype=float)
            ex_med = float(np.median(excess))
            ex_mean = float(np.mean(excess))
            ex_beat = float(np.mean(excess > 0))
            _, ex_pw = wilcoxon_test(excess, alternative="greater")
            print(
                f"  - Equal-Weighted Alpha vs {primary} (n={len(excess)}): "
                f"Median: {ex_med * 100:+.2f}% | Mean: {ex_mean * 100:+.2f}% | "
                f"Beat Rate: {ex_beat * 100:.1f}% | Wilcoxon p: {ex_pw:.4f}"
            )


@app.command()
def main(
    config: str,
    top: int = 20,
    statistics: bool = True,
    show_coverage: bool = False,
) -> None:
    """Run the Thanksgiving seasonality analysis with statistical significance tests.

    Args:
        config: Path to YAML configuration file
        top: Number of top-ranked symbols to display
        statistics: Compute bootstrap CIs and significance tests (default: True)
        show_coverage: Display year-by-year data coverage table
    """
    # Load configuration
    cfg = Config(**yaml.safe_load(Path(config).read_text()))

    # Load deduplicated universe of symbols
    symbols = load_universe(cfg.universe)

    # Pre-compute window dates for all configured years
    window_dates: List[Tuple[int, pd.Timestamp, pd.Timestamp]] = []
    for year in range(cfg.start_year, cfg.end_year + 1):
        try:
            open_day, close_day = holiday_window_dates(
                year, cfg.window.days_before, cfg.window.days_after, cfg.holiday
            )
            window_dates.append((year, open_day, close_day))
        except Exception as e:
            print(f"Warning: Failed to process year {year}: {e}")
            continue

    if not window_dates:
        print("Error: No valid trading windows calculated.")
        raise typer.Exit(code=1)

    overall_start = min(od for _, od, _ in window_dates) - pd.Timedelta(days=7)
    overall_end = max(cd for _, _, cd in window_dates) + pd.Timedelta(days=7)

    # Initialize data provider with configured cache settings
    prov = YahooProvider(cache_dir=Path(cfg.cache.dir), use_cache=cfg.cache.enabled)

    # Collect returns with a single download per symbol
    rows: List[Tuple[str, int, float]] = []

    print(f"Analyzing {len(symbols)} symbols from {cfg.start_year} to {cfg.end_year}...")

    for s in symbols:
        try:
            df = prov.get_ohlc(s, overall_start.date(), overall_end.date())
            if df.is_empty():
                continue
            for year, open_day, close_day in window_dates:
                r = compute_return(df, open_day, close_day)
                if r is not None:
                    rows.append((s, year, r))
        except Exception:
            # Skip individual symbol errors but continue processing
            pass

    if not rows:
        print("Error: No data collected. Please check your configuration and data availability.")
        raise typer.Exit(code=1)

    # Aggregate and rank with statistical tests
    ranking = aggregate_per_symbol(
        rows,
        min_trades=cfg.ranking.min_trades,
        compute_statistics=statistics,
        confidence_level=0.95,
        sort_by=cfg.ranking.sort_by,
    )

    unique_symbols = len(set(r[0] for r in rows))
    ranked_symbols = len(ranking)
    no_data_count = len(symbols) - unique_symbols
    below_min_trades = unique_symbols - ranked_symbols
    print(f"Collected {len(rows)} return observations across {unique_symbols} symbols")
    print(
        f"Universe contained {len(symbols)} symbols; {no_data_count} had no data, "
        f"{below_min_trades} excluded (< {cfg.ranking.min_trades} observations); "
        f"{ranked_symbols} ranked"
    )

    # Show coverage by year if requested
    if show_coverage:
        coverage = compute_coverage_by_year(
            rows, cfg.start_year, cfg.end_year, universe_size=len(symbols)
        )
        print("\n" + "=" * 50)
        print("DATA COVERAGE BY YEAR")
        print("=" * 50)
        print(format_coverage_table(coverage))
        print("")

    # Export results
    out_dir = Path(cfg.output.dir)
    export_tables(ranking, out_dir, cfg.output.formats)

    # Display top N with significance indicators
    print(f"\nTop {top} symbols by median return:")
    display_df = ranking.head(top).to_pandas()

    # Format display columns
    if statistics and "significant" in display_df.columns:
        # Add significance indicator
        display_df["sig"] = display_df["significant"].apply(lambda x: "***" if x else "")

        # Select key columns for display
        display_cols = [
            "symbol",
            "n",
            "median_return",
            "win_rate",
            "p_value_corrected",
            "sig",
            "sharpe",
        ]
        display_cols = [c for c in display_cols if c in display_df.columns]

        print(display_df[display_cols].to_string(index=False))
        print("\n*** = Statistically significant after Benjamini-Hochberg correction (FDR < 0.05)")
    else:
        print(display_df.to_string(index=False))

    print(f"\nFull results saved to {out_dir}/")

    if statistics:
        sig_count = int(ranking["significant"].sum()) if "significant" in ranking.columns else 0
        total_count = len(ranking)
        pct_sig = (sig_count / total_count * 100) if total_count > 0 else 0.0
        print("\nStatistical Summary:")
        print(
            f"  - {sig_count} of {total_count} stocks show statistically significant positive returns"
        )
        print(f"  - {pct_sig:.1f}% pass significance test (Wilcoxon + BH correction)")

    _print_portfolio_and_benchmarks(
        rows=rows,
        window_dates=window_dates,
        index_symbols=cfg.index_symbols,
        prov=prov,
        overall_start=overall_start,
        overall_end=overall_end,
    )


if __name__ == "__main__":
    app()
