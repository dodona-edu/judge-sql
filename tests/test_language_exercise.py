"""Test the judge on an exercise with a database and solution per language."""

import json
import re
import runpy
import sqlite3
from io import StringIO
from pathlib import Path

import pytest

from .fake_in_out import fake_in_out

ROOT_PATH = Path(__file__).resolve().parent.parent


def _make_database(path: Path, create: str, insert: str) -> None:
    with sqlite3.connect(path) as connection:
        connection.execute(create)
        connection.execute(insert)
    connection.close()


@pytest.fixture
def exercise(tmp_path: Path) -> Path:
    resources = tmp_path / "evaluation"
    resources.mkdir()
    _make_database(
        resources / "astronauten.sqlite",
        "CREATE TABLE astronauten (naam TEXT, land TEXT)",
        "INSERT INTO astronauten VALUES ('Neil', 'VS')",
    )
    _make_database(
        resources / "astronauts.en.sqlite",
        "CREATE TABLE astronauts (name TEXT, country TEXT)",
        "INSERT INTO astronauts VALUES ('Neil', 'US')",
    )
    (resources / "solution.sql").write_text("SELECT naam FROM astronauten;\n", encoding="utf-8")
    (resources / "solution.en.sql").write_text("SELECT name FROM astronauts;\n", encoding="utf-8")
    return resources


def _statuses(output: str) -> list[str]:
    return re.findall(r'"enum": "([a-z ]+)"', output)


def _judge(exercise: Path, monkeypatch: pytest.MonkeyPatch, language: str, query: str, **extra_config: object) -> str:
    tmp_path = exercise.parent
    submission = tmp_path / f"submission_{language}.sql"
    submission.write_text(query, encoding="utf-8")
    config = {
        "memory_limit": "99999999",
        "time_limit": "99999999",
        "programming_language": "sql",
        "natural_language": language,
        "resources": str(exercise),
        "source": str(submission),
        "judge": str(ROOT_PATH),
        "workdir": str(tmp_path),
        **extra_config,
    }

    monkeypatch.chdir(tmp_path)
    with fake_in_out(StringIO(json.dumps(config))) as (out, err):
        runpy.run_path(str(ROOT_PATH / "sql_judge.py"))

    assert err.getvalue().strip() == ""

    return out.getvalue()


@pytest.mark.parametrize(
    ("language", "query", "accepted"),
    [
        ("nl", "SELECT naam FROM astronauten;", True),
        ("en", "SELECT name FROM astronauts;", True),
        ("en", "SELECT naam FROM astronauten;", False),
        ("nl", "SELECT name FROM astronauts;", False),
    ],
)
def test_language_dependent_exercise(
    exercise: Path, monkeypatch: pytest.MonkeyPatch, language: str, query: str, *, accepted: bool
) -> None:
    output = _judge(exercise, monkeypatch, language, query)

    assert set(_statuses(output)) == ({"correct"} if accepted else {"compilation error"})


def test_listed_databases_use_language_versions(exercise: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    databases = exercise / "databases"
    databases.mkdir()
    _make_database(databases / "b.sqlite", "CREATE TABLE b (x INTEGER)", "INSERT INTO b VALUES (1)")
    _make_database(databases / "a.sqlite", "CREATE TABLE a (x INTEGER)", "INSERT INTO a VALUES (1)")
    _make_database(databases / "a.nl.sqlite", "CREATE TABLE ab (kolom INTEGER)", "INSERT INTO ab VALUES (1)")
    (exercise / "solution.sql").write_text("SELECT 1 AS x;\n", encoding="utf-8")
    (exercise / "solution.en.sql").unlink()
    listed = {"database_files": ["./databases/b.sqlite", "./databases/a.sqlite"]}

    for language, expected in [
        ("nl", ["./databases/b.sqlite", "./databases/a.nl.sqlite"]),
        ("en", ["./databases/b.sqlite", "./databases/a.sqlite"]),
    ]:
        output = _judge(exercise, monkeypatch, language, "SELECT 1 AS x;", **listed)

        assert set(_statuses(output)) == {"correct"}
        assert re.findall(r"-- sqlite3 ([^\s\\]+)", output) == expected
