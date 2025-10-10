from __future__ import annotations
from pathlib import Path
import subprocess as sp
from pysradb.sraweb import SRAweb

def sra_metadata(identifier: str):
    return SRAweb().sra_metadata(identifier, detailed=True)

def download_sra(identifier: str, raw_dir: Path) -> list[Path]:
    raw_dir = Path(raw_dir); raw_dir.mkdir(parents=True, exist_ok=True)
    sp.run(["prefetch", identifier], check=True)
    sp.run(["fasterq-dump", identifier, "--split-files", "-O", str(raw_dir)], check=True)
    fastqs = sorted(raw_dir.glob(f"{identifier}*.fastq*"))
    if not fastqs:
        raise FileNotFoundError(f"No FASTQ for {identifier} in {raw_dir}")
    return fastqs
