from pathlib import Path
import subprocess as sp
from typing import Optional

def align_mem(reference: Path, r1: Path, r2: Optional[Path]=None, *, threads: int=4, out: Optional[Path]=None) -> Path:
    reference, r1 = Path(reference), Path(r1)
    sam = Path(out) if out else Path("aln.sam")
    cmd = ["bwa-mem2", "mem", "-t", str(threads), str(reference), str(r1)]
    if r2:
        cmd.append(str(Path(r2)))
    with sam.open("w") as fh:
        sp.run(cmd, stdout=fh, check=True)
    return sam
