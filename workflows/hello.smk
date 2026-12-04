# workflows/hello_batch.smk
from pathlib import Path

configfile: "config/hello.yaml"          # contains:  names_file: names.txt  /  outdir: results

SCRIPTS = Path(workflow.basedir).parent / "scripts"

# one name per line; skip blanks and comments, drop duplicates but keep order
NAMES = list(dict.fromkeys(
    line.strip()
    for line in open(config["names_file"])
    if line.strip() and not line.lstrip().startswith("#")
))

rule all:
    input:
        expand("{outdir}/{name}.txt", outdir=config["outdir"], name=NAMES)

rule hello:
    output:
        "{outdir}/{name}.txt"
    log:
        "{outdir}/logs/{name}.log"
    shell:
        "python {SCRIPTS}/cli.py {wildcards.name:q} > {output} 2> {log}"