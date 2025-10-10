from __future__ import annotations
from pathlib import Path
import subprocess as sp
from typing import Sequence

def cutadapt(reads: Sequence[Path | str], trimmed_dir: Path | str, *, adapter: str="AGATCGGAAGAGC",
             q: int=20, min_len: int=30) -> list[Path]:
    reads = [Path(r) for r in reads]
    outdir = Path(trimmed_dir); outdir.mkdir(parents=True, exist_ok=True)

    if len(reads) == 2:
        out1 = outdir / f"{reads[0].stem}_trimmed.fastq.gz"
        out2 = outdir / f"{reads[1].stem}_trimmed.fastq.gz"
        cmd = ["cutadapt","-a",adapter,"-A",adapter,"-o",str(out1),"-p",str(out2),
               str(reads[0]),str(reads[1]),"--quality-cutoff",str(q),"--minimum-length",str(min_len)]
        sp.run(cmd, check=True)
        return [out1, out2]

    out1 = outdir / f"{reads[0].stem}_trimmed.fastq.gz"
    cmd = ["cutadapt","-a",adapter,"-o",str(out1),str(reads[0]),
           "--quality-cutoff",str(q),"--minimum-length",str(min_len)]
    sp.run(cmd, check=True)
    return [out1]

def fastp(r1: Path | str, r2: Path | str, out1: Path | str, out2: Path | str,
          *, threads: int=4, html: Path | str="fastp_report.html", json: Path | str="fastp_report.json") -> tuple[Path, Path]:
    r1, r2, out1, out2 = map(Path, (r1, r2, out1, out2))
    out1.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["fastp","-i",str(r1),"-I",str(r2),"-o",str(out1),"-O",str(out2),
           "--detect_adapter_for_pe","--thread",str(threads),
           "--html",str(html),"--json",str(json)]
    sp.run(cmd, check=True)
    return out1, out2
