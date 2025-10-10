from pathlib import Path
import subprocess as sp

def flagstat(bam, out=None):
    bam = Path(bam)
    out = Path(out) if out else Path(f"flagstat_{bam.stem}.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w") as fh:
        sp.run(["samtools", "flagstat", str(bam)], stdout=fh, check=True)
    return out

def alignment_summary(ref_fa, bam, out="alignment_metrics.txt"):
    ref_fa, bam, out = Path(ref_fa), Path(bam), Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sp.run(["picard", "CollectAlignmentSummaryMetrics", f"R={ref_fa}", f"I={bam}", f"O={out}"], check=True)
    return out

def insert_size(bam, out="insert_size_metrics.txt"):
    bam, out = Path(bam), Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    pdf = out.with_suffix(".pdf")
    sp.run(["picard", "CollectInsertSizeMetrics", f"I={bam}", f"O={out}", f"H={pdf}", "M=0.5"], check=True)
    return out, pdf

def samtools_stats(bam, out="samtools_stats.txt"):
    bam, out = Path(bam), Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w") as fh:
        sp.run(["samtools", "stats", str(bam)], stdout=fh, check=True)
    return out

def gc_bias(bam, ref_fa, out="gc_bias_metrics.txt"):
    bam, ref_fa, out = Path(bam), Path(ref_fa), Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    chart = out.with_suffix(".pdf")
    summary = out.with_name(out.stem + "_summary.txt")
    sp.run(["picard", "CollectGcBiasMetrics", f"I={bam}", f"O={out}", f"CHART={chart}", f"S={summary}", f"R={ref_fa}"], check=True)
    return out, chart, summary
