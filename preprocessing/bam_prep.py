from __future__ import annotations
from pathlib import Path
import subprocess as sp

def add_read_groups(input_bam: Path | str, output_bam: Path | str,
                    *, rgid: str="1", rglb: str="lib1", rgpl: str="illumina",
                    rgpu: str="unit1", rgsm: str="sample") -> Path:
    input_bam, output_bam = Path(input_bam), Path(output_bam)
    output_bam.parent.mkdir(parents=True, exist_ok=True)
    sp.run(["picard","AddOrReplaceReadGroups",
            f"I={input_bam}", f"O={output_bam}",
            f"RGID={rgid}", f"RGLB={rglb}", f"RGPL={rgpl}", f"RGPU={rgpu}", f"RGSM={rgsm}"],
           check=True)
    return output_bam

def generate_bqsr_table(input_bam: Path | str, reference_fasta: Path | str,
                        known_sites_vcf: Path | str, output_table: Path | str) -> Path:
    input_bam, reference_fasta, known_sites_vcf, output_table = map(Path, (input_bam, reference_fasta, known_sites_vcf, output_table))
    output_table.parent.mkdir(parents=True, exist_ok=True)
    sp.run(["gatk","BaseRecalibrator","-I",str(input_bam),"-R",str(reference_fasta),
            "--known-sites",str(known_sites_vcf),"-O",str(output_table)],
           check=True)
    return output_table

def apply_bqsr(input_bam: Path | str, reference_fasta: Path | str,
               bqsr_table: Path | str, output_bam: Path | str) -> Path:
    input_bam, reference_fasta, bqsr_table, output_bam = map(Path, (input_bam, reference_fasta, bqsr_table, output_bam))
    output_bam.parent.mkdir(parents=True, exist_ok=True)
    sp.run(["gatk","ApplyBQSR","-I",str(input_bam),"-R",str(reference_fasta),
            "--bqsr-recal-file",str(bqsr_table),"-O",str(output_bam)],
           check=True)
    return output_bam
