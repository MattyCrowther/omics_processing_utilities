from pathlib import Path
import subprocess as sp

def fastqc(reads, qc_dir):
    reads = [Path(r) for r in reads]
    qc_dir = Path(qc_dir); qc_dir.mkdir(parents=True, exist_ok=True)
    sp.run(["fastqc", "-o", str(qc_dir), *map(str, reads)], check=True)
    return qc_dir

def multiqc(target_dir, out_dir=None):
    target_dir = Path(target_dir)
    out_dir = Path(out_dir) if out_dir else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = ["multiqc", str(target_dir)]
    if out_dir != target_dir:
        cmd += ["-o", str(out_dir)]
    sp.run(cmd, check=True)
    return out_dir

def qualimap_bam(bam, out_dir="qualimap_report", threads=4):
    bam = Path(bam)
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    sp.run(["qualimap", "bamqc", "-bam", str(bam), "-outdir", str(out_dir), "-nt", str(threads)], check=True)
    return out_dir
