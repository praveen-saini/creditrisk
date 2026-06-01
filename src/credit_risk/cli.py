"""Console script for creditrisk."""

import typer
from rich.console import Console

from creditrisk import utils

app = typer.Typer()
console = Console()


@app.command()
def main() -> None:
    """Console script for creditrisk."""
    console.print("Replace this message by putting your code into creditrisk.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
