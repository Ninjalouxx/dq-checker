from dataclasses import dataclass, field
from typing import Any

import pandas as pd

from dq_checker.logger import get_logger

logger = get_logger(__name__)


@dataclass
class CheckResult:
    """Résultat standardisé d'une règle de qualité de données."""

    name: str
    column: str | None
    passed: bool
    failed_count: int
    total_count: int
    details: dict[str, Any] = field(default_factory=dict)


def check_missing_values(df: pd.DataFrame, max_null_ratio: float = 0.0) -> list[CheckResult]:
    """Bouchon (stub) : vérifie le taux de valeurs manquantes par colonne."""
    logger.info("Exécution du check bouchon check_missing_values sur %d lignes", len(df))
    results: list[CheckResult] = []
    total = len(df)

    for col in df.columns:
        failed = int(df[col].isna().sum())
        ratio = (failed / total) if total > 0 else 0.0
        passed = ratio <= max_null_ratio
        results.append(
            CheckResult(
                name="missing_values",
                column=str(col),
                passed=passed,
                failed_count=failed,
                total_count=total,
                details={"null_ratio": round(ratio, 4), "max_null_ratio": max_null_ratio},
            )
        )

    return results
