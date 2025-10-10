# Omic Utils

**Omic Utils** is a lightweight Python library that wraps common command-line tools for *genomics data processing*.  
It provides clean, modular interfaces for raw read handling, alignment, and quality evaluation.  
Designed for integration into custom pipelines and reproducible workflows.

```
omix_utils/
├── acquisition/ # Data and reference acquisition
│ ├── sra.py
│ └── reference.py
├── preprocessing/ # Read trimming and BAM preprocessing
│ ├── trim.py
│ └── bam_prep.py
├── alignment/ # Reference indexing, alignment, BAM post-processing
│ ├── index.py
│ ├── map.py
│ └── postproc.py
├── evaluation/ # QC, metrics, and coverage analysis
│ ├── qc_tools.py
│ ├── alignment_metrics.py
│ ├── coverage.py
│ └── assembly_metrics.py
├── assembly/ # De novo assembly
│ └── spades.py
└── utils/
└── init.py
```

## Scope
| Module | Purpose | Key Tools |
|---------|----------|-----------|
| **acquisition** | Fetch raw reads and reference genomes | `prefetch`, `fasterq-dump`, `wget` |
| **preprocessing** | Trim adapters, add read groups, recalibrate | `cutadapt`, `fastp`, `picard`, `gatk` |
| **alignment** | Index, align, sort, and deduplicate | `bwa-mem2`, `samtools` |
| **evaluation** | Compute and visualize QC and coverage metrics | `fastqc`, `multiqc`, `picard`, `mosdepth`, `qualimap`, `quast` |
| **assembly** | Perform de novo assembly | `spades.py` |

## Installation
Omix Utils is purely a Python wrapper around command-line tools.  
Ensure these dependencies are installed and in `$PATH`:
```bash
samtools
bwa-mem2
picard
gatk
mosdepth
qualimap
fastqc
multiqc
cutadapt
fastp
spades.py
quast
```
Then clone and install:

```bash
git clone https://github.com/yourname/omix_utils.git
cd omix_utils
pip install -e .
```

### Quick Examples
#### 1. Download and Trim Reads
```python
from omix_utils.acquisition.sra import download_sra
from omix_utils.preprocessing.trim import cutadapt

reads = download_sra("SRR123456", "raw/")
trimmed = cutadapt(reads, "trimmed/")
```

#### 2. Align and Process BAM
```python
from omix_utils.alignment.map import align_ends
from omix_utils.alignment.postproc import sort_bam, mark_duplicates

sam = align_ends("ref/genome.fa", "trimmed/read1.fq.gz", "trimmed/read2.fq.gz")
sorted_bam = sort_bam(sam)
dedup_bam = mark_duplicates(sorted_bam)
```
#### 3. Evaluate Alignment
```python
from omix_utils.evaluation import flagstat, alignment_summary, mosdepth

flagstat(dedup_bam, "qc/flagstat.txt")
alignment_summary("ref/genome.fa", dedup_bam, "qc/alignment_metrics.txt")
mosdepth(dedup_bam, prefix="qc/sample")
```
#### 4. De Novo Assembly
```python
from omix_utils.assembly.spades import run_spades

run_spades("trimmed/read1.fq.gz", "trimmed/read2.fq.gz", out_dir="assembly/")
```

#### Expected I/O Conventions
| Stage         | Input         | Output                           |
| ------------- | ------------- | -------------------------------- |
| Acquisition   | SRA accession | FASTQ                            |
| Preprocessing | FASTQ         | Trimmed FASTQ / recalibrated BAM |
| Alignment     | FASTA + FASTQ | Sorted BAM                       |
| Evaluation    | BAM           | QC reports and plots             |
| Assembly      | FASTQ         | Contigs FASTA                    |


