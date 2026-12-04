#!python
import typer

from src.test_wkfl_scripts.hello import hello


def main(name: str):
    print(hello(name))


def cli():
    typer.run(main)


if __name__ == "__main__":
    import sys

    print(sys.executable)

    cli()
