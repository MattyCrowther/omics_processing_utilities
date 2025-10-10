from __future__ import annotations
from pathlib import Path
import subprocess as sp
from typing import Optional

def _run(cmd: list[str]) -> None:
    sp.run(cmd, check=True)

def sam_to_bam(sam: Path, *, out: Optional[Path]=None, cleanup: bool=False) -> Path:
    sam = Path(sam)
    if not sam.exists() or sam.stat().st_size == 0:
        raise FileNotFoundError(f"Bad SAM: {sam}")
    bam = Path(out) if out else sam.with_suffix(".bam")
    _run(["samtools", "view", "-b", str(sam), "-o", str(bam)])
    if cleanup:
        sam.unlink(missing_ok=True)
    return bam

def sort_bam(bam: Path, *, out: Optional[Path]=None, cleanup: bool=False) -> Path:
    bam = Path(bam)
    sorted_bam = Path(out) if out else bam.with_name(bam.stem + "_sorted.bam")
    _run(["samtools", "sort", "-o", str(sorted_bam), str(bam)])
    if cleanup:
        bam.unlink(missing_ok=True)
    return sorted_bam

def index_bam(bam: Path) -> Path:
    bam = Path(bam)
    _run(["samtools", "index", str(bam)])
    return bam.with_suffix(".bam.bai")

def mark_duplicates(bam: Path, *, out: Optional[Path]=None, cleanup: bool=False) -> Path:
    bam = Path(bam)
    name_sorted = bam.with_name(bam.stem + "_namesort.bam")
    fixmate_bam = bam.with_name(bam.stem + "_fixmate.bam")
    coord_sorted = bam.with_name(bam.stem + "_coord.bam")
    dedup_bam = Path(out) if out else bam.with_name(bam.stem + "_dedup.bam")
    _run(["samtools", "sort", "-n", "-o", str(name_sorted), str(bam)])
    _run(["samtools", "fixmate", "-m", str(name_sorted), str(fixmate_bam)])
    _run(["samtools", "sort", "-o", str(coord_sorted), str(fixmate_bam)])
    _run(["samtools", "markdup", "-r", str(coord_sorted), str(dedup_bam)])
    _run(["samtools", "index", str(dedup_bam)])
    if cleanup:
        for f in (name_sorted, fixmate_bam, coord_sorted, coord_sorted.with_suffix(".bam.bai"), bam):
            f.unlink(missing_ok=True)
    return dedup_bam
