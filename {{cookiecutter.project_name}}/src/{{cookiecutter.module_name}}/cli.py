"""Console script for {{cookiecutter.module_name}}."""

import typer
from rich.console import Console
from dotenv import load_dotenv
from {{cookiecutter.module_name}} import utils

app = typer.Typer(
    no_args_is_help=True,
    context_settings={"help_option_names": ["-h", "--help"]},
)
console = Console()
load_dotenv()


@app.command()
def main():
    """Console script for {{cookiecutter.module_name}}."""
    console.print("Replace this message by putting your code into "
               "{{cookiecutter.module_name}}.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
