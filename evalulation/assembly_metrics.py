from pathlib import Path
import subprocess as sp

def quast(contigs_fa, out_dir="quast_output", ref_fa=None, ref_gff=None):
    contigs_fa, out_dir = Path(contigs_fa), Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = ["quast", str(contigs_fa), "-o", str(out_dir)]
    if ref_fa:  cmd += ["-r", str(ref_fa)]
    if ref_gff: cmd += ["-g", str(ref_gff)]
    sp.run(cmd, check=True)
    return out_dir
