import argparse
import sys
from pathlib import Path

import pandas as pd

from dq_checker.checks import CheckResult, check_missing_values
from dq_checker.logger import get_logger

logger = get_logger(__name__)


def _print_results(results: list[CheckResult]) -> None:
    for res in results:
        status = "PASS" if res.passed else "FAIL"
        col_label = res.column or "<table_entire>"
        logger.info(
            "[%s] %s | col=%s | anomalies=%d/%d | details=%s",
            status,
            res.name,
            col_label,
            res.failed_count,
            res.total_count,
            res.details,
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dq-check",
        description="Vérifie la qualité d'un jeu de données CSV via pandas.DataFrame.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Lance les vérifications sur un fichier CSV.")
    run_parser.add_argument("--input", required=True, help="Chemin vers le fichier CSV d'entrée.")
    run_parser.add_argument(
        "--max-nulls",
        type=float,
        default=0.0,
        help="Ratio maximal de valeurs manquantes autorisé par colonne (ex. 0.05 pour 5%%).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        csv_path = Path(args.input)
        if not csv_path.exists():
            logger.error("Fichier introuvable : %s", csv_path)
            return 1

        df = pd.read_csv(csv_path)
        results = check_missing_values(df, max_null_ratio=args.max_nulls)
        _print_results(results)

        all_passed = all(r.passed for r in results)
        return 0 if all_passed else 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
