from __future__ import annotations
from pathlib import Path
import urllib.request

def download_reference_genome(url: str, filename: str, target_dir: Path | str = "ref") -> Path:
    ref_dir = Path(target_dir); ref_dir.mkdir(parents=True, exist_ok=True)
    dest = ref_dir / filename
    if not dest.exists():
        urllib.request.urlretrieve(url, dest)
    return dest
