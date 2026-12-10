import pandas as pd

from dq_checker.checks import CheckResult, check_missing_values


def test_check_missing_values_all_pass_when_no_nulls() -> None:
    df = pd.DataFrame(
        {
            "id": [1, 2, 3],
            "name": ["Alice", "Bob", "Charlie"],
        }
    )

    results = check_missing_values(df)

    assert len(results) == 2
    assert all(isinstance(r, CheckResult) for r in results)
    assert all(r.name == "missing_values" for r in results)
    assert all(r.passed is True for r in results)
    assert all(r.failed_count == 0 for r in results)
    assert all(r.total_count == 3 for r in results)
    assert results[0].column == "id"
    assert results[0].details == {"null_ratio": 0.0, "max_null_ratio": 0.0}
    assert results[1].column == "name"
    assert results[1].details == {"null_ratio": 0.0, "max_null_ratio": 0.0}


def test_check_missing_values_respects_max_null_ratio() -> None:
    df = pd.DataFrame(
        {
            "a": [1.0, None, 3.0, 4.0],  # 1/4 = 0.25
            "b": [None, None, 3.0, 4.0],  # 2/4 = 0.50
        }
    )

    results = check_missing_values(df, max_null_ratio=0.25)

    assert len(results) == 2

    res_a = results[0]
    assert res_a.column == "a"
    assert res_a.passed is True
    assert res_a.failed_count == 1
    assert res_a.total_count == 4
    assert res_a.details == {"null_ratio": 0.25, "max_null_ratio": 0.25}

    res_b = results[1]
    assert res_b.column == "b"
    assert res_b.passed is False
    assert res_b.failed_count == 2
    assert res_b.total_count == 4
    assert res_b.details == {"null_ratio": 0.5, "max_null_ratio": 0.25}


def test_check_missing_values_empty_dataframe() -> None:
    df = pd.DataFrame({"col1": pd.Series([], dtype="float64"), "col2": pd.Series([], dtype="object")})

    results = check_missing_values(df, max_null_ratio=0.0)

    assert len(results) == 2
    for res in results:
        assert res.passed is True
        assert res.failed_count == 0
        assert res.total_count == 0
        assert res.details == {"null_ratio": 0.0, "max_null_ratio": 0.0}