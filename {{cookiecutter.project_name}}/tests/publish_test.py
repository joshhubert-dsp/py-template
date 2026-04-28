from __future__ import annotations

import sys
from importlib import metadata
from importlib.resources import files


def main() -> None:
    """test run by publish-pypi workflow on both sdist and wheel"""

    # 1) Import
    import {{cookiecutter.module_name}}  # noqa: F401

    # 2) Package data is present in installed artifact
    nonpy_files_to_check = ["LIST_NONPY_FILES"]
    for f in nonpy_files_to_check:
        assert (files("{{cookiecutter.module_name}}") / f).is_file(), f"Missing file in package data: {f}"

    # 3) [EXTRA PACKAGE SPECIFIC TESTS HERE]
    # ...

    print("publish_test: ok", file=sys.stderr)


if __name__ == "__main__":
    main()
