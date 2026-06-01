"""Console script for credit_risk."""

import typer
from rich.console import Console

from credit_risk import utils

app = typer.Typer()
console = Console()


@app.command()
def main() -> None:
    """Console script for credit_risk."""
    console.print("Replace this message by putting your code into credit_risk.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
