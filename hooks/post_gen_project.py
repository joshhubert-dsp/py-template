import shutil
import subprocess
from pathlib import Path


def run_import_tests():
    install = subprocess.run("uv sync".split())
    assert install.returncode == 0
    ptest = subprocess.run("uv run pytest".split())
    assert ptest.returncode == 0


def remove_clutter():
    # get rid of placeholder __init__ text
    (Path("src") / "{{cookiecutter.module_name}}" / "__init__.py").write_text("")

    # remove any crap in tests/
    test_p = Path("tests")

    for f in test_p.iterdir():
        if f.name != "__init__.py":
            if f.is_dir():
                shutil.rmtree(f)
            else:
                f.unlink()
    assert test_p.exists()


def main():
    # run_import_tests()
    remove_clutter()


if __name__ == "__main__":
    main()
