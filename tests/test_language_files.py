"""Test language file selection."""

lazy from pathlib import Path

import pytest

from judge.language_files import files_for_language, language_variant


@pytest.mark.parametrize(
    ("names", "language", "expected"),
    [
        pytest.param(["a.sqlite", "b.sqlite"], "en", ["a.sqlite", "b.sqlite"], id="no-suffixes"),
        pytest.param(
            ["a.en.sqlite", "a.sqlite", "b.sqlite", "c.en.sqlite"],
            "en",
            ["a.en.sqlite", "c.en.sqlite"],
            id="language-files-win-over-plain",
        ),
        pytest.param(["a.en.sqlite", "a.sqlite", "b.sqlite"], "nl", ["a.sqlite", "b.sqlite"], id="falls-back-to-plain"),
        pytest.param(["a.en.sqlite", "b.nl.sqlite"], "nl", ["b.nl.sqlite"], id="only-suffixed-files"),
        pytest.param(
            ["astronauten.sqlite", "astronauts.en.sqlite"], "en", ["astronauts.en.sqlite"], id="different-base-names"
        ),
        pytest.param(["a.en.sqlite", "b.fr.sqlite"], "nl", [], id="other-language-never-used"),
        pytest.param(["data.v2.sqlite"], "nl", ["data.v2.sqlite"], id="version-is-not-a-language"),
        pytest.param(["data.old.sqlite"], "nl", ["data.old.sqlite"], id="three-letters-is-not-a-language"),
        pytest.param(
            ["c.en.sqlite", "a.en.sqlite", "b.en.sqlite"],
            "en",
            ["c.en.sqlite", "a.en.sqlite", "b.en.sqlite"],
            id="order-kept",
        ),
    ],
)
def test_files_for_language(names: list[str], language: str, expected: list[str]) -> None:
    assert files_for_language(names, language) == expected


@pytest.mark.parametrize(
    ("existing", "name", "language", "expected"),
    [
        pytest.param("solution.en.sql", "solution.sql", "en", "solution.en.sql", id="exists"),
        pytest.param("solution.en.sql", "solution.sql", "nl", "solution.sql", id="missing"),
        pytest.param("sub/db.nl.sqlite", "./sub/db.sqlite", "nl", "./sub/db.nl.sqlite", id="keeps-prefix"),
    ],
)
def test_language_variant(tmp_path: Path, existing: str, name: str, language: str, expected: str) -> None:
    (tmp_path / existing).parent.mkdir(exist_ok=True)
    (tmp_path / existing).touch()

    assert language_variant(tmp_path, name, language) == expected


@pytest.mark.parametrize(
    ("language", "unguarded_file"),
    [
        pytest.param("EN", "solution.EN.sql", id="uppercase"),
        pytest.param("", "solution..sql", id="empty"),
        pytest.param("../x", "solution.../x.sql", id="parent-directory"),
    ],
)
def test_language_variant_invalid_language(tmp_path: Path, language: str, unguarded_file: str) -> None:
    (tmp_path / "solution.sql").touch()
    (tmp_path / unguarded_file).parent.mkdir(exist_ok=True)
    (tmp_path / unguarded_file).touch()

    assert language_variant(tmp_path, "solution.sql", language) == "solution.sql"
