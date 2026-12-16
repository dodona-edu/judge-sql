"""Select language-specific exercise files by file name suffix (`solution.en.sql`)."""

import re
from pathlib import PurePath
lazy from pathlib import Path

_LANGUAGE = re.compile(r"[a-z]{2}")


def _language_of(name: str) -> str | None:
    """Return the language suffix of a file name, e.g. `en` for `data.en.sqlite`."""
    suffix = PurePath(PurePath(name).stem).suffix.removeprefix(".")
    return suffix if _LANGUAGE.fullmatch(suffix) else None


def language_variant(directory: Path, name: str, language: str) -> str:
    """Return the name of the language version of a file if it exists, else the name itself.

    Args:
        directory: directory that `name` is relative to
        name: configured file name, e.g. `solution.sql` or `./databases/db.sqlite`
        language: natural language of the submission, e.g. `en`

    Returns:
        `name` with the language before the extension (`solution.en.sql`) if that file exists in
        `directory`, otherwise `name`; always `name` if `language` is not two lowercase letters
    """
    if not _LANGUAGE.fullmatch(language):
        return name

    extension = PurePath(name).suffix
    variant = f"{name.removesuffix(extension)}.{language}{extension}"

    return variant if (directory / variant).exists() else name


def files_for_language(names: list[str], language: str) -> list[str]:
    """Pick the files for one language from the files of a directory.

    Args:
        names: file names in the directory, e.g. its `*.sqlite` files
        language: natural language of the submission, e.g. `en`

    Returns:
        the names with the suffix of `language` if there are any, otherwise the names without a
        language suffix; names with another language suffix are never returned
    """
    localized = [name for name in names if _language_of(name) == language]

    return localized or [name for name in names if _language_of(name) is None]
