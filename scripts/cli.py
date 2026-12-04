import typer

from test_wkfl_scripts.hello import hello

def main(name: str):
    print(hello(name))


if __name__ == "__main__":
    typer.run(main)