#!python
import subprocess
import sys
from importlib.resources import files


def main() -> None:
    args = sys.argv[1:]
    print(args)
    if not args or args[0] in ("-h", "--help"):
        wf = files("workflows")
        names = sorted(p.stem for p in wf.iterdir() if p.name.endswith(".smk"))
        sys.exit(
            "usage: smk.py <workflow> [snakemake args]\n"
            "available: " + ", ".join(names)
        )

    name, rest = args[0], args[1:]
    print(name, rest)
    smk = files("workflows") / f"{name}.smk"
    if not smk.is_file():
        sys.exit(f"unknown workflow: {name}")

    cmd = [sys.executable, "-m", "snakemake", "-s", str(smk), *rest]
    sys.exit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
