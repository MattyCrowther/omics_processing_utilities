from pathlib import Path
import subprocess as sp
import pandas as pd
import matplotlib.pyplot as plt

def mosdepth(bam, prefix=None, threads=4):
    bam = Path(bam)
    prefix = Path(prefix) if prefix else Path(bam.stem)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    sp.run(["mosdepth", "--threads", str(threads), str(prefix), str(bam)], check=True)
    return {
        "summary": prefix.with_suffix(".mosdepth.summary.txt"),
        "regions": prefix.with_name(f"{prefix.name}.regions.bed.gz"),
        "per_base": prefix.with_name(f"{prefix.name}.per-base.bed.gz"),
    }

def coverage_hist(per_base_bed_gz, out=None, bins=100, max_depth=100):
    per_base_bed_gz = Path(per_base_bed_gz)
    out = Path(out) if out else per_base_bed_gz.with_name(f"{per_base_bed_gz.stem}_depth_hist.png")
    out.parent.mkdir(parents=True, exist_ok=True)

    # per-base BED is usually gzipped
    df = pd.read_csv(per_base_bed_gz, sep="\t", header=None, compression="infer",
                     names=["chrom", "start", "end", "depth"])
    plt.figure()
    plt.hist(df["depth"], bins=bins, range=(0, max_depth))
    plt.xlabel("Depth"); plt.ylabel("Number of Bases"); plt.title("Coverage Depth Distribution")
    plt.tight_layout(); plt.savefig(out); plt.close()
    return out
