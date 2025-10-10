from pathlib import Path
import subprocess as sp

_INDEX_EXTS = [".0123", ".amb", ".ann", ".bwt.2bit.64", ".pac", ".sa"]

def index_reference(fasta: Path) -> None:
    fasta = Path(fasta)
    if not fasta.exists():
        raise FileNotFoundError(f"FASTA not found: {fasta}")
    idx = [fasta.with_suffix(fasta.suffix + ext) for ext in _INDEX_EXTS]
    if all(p.exists() for p in idx):
        return
    sp.run(["bwa-mem2", "index", str(fasta)], check=True)
