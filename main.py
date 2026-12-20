import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    scene = here / "scene.jpg"
    if not scene.is_file() or scene.stat().st_size == 0:
        raise FileNotFoundError("scene.jpg missing or empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(scene, target)
    if target.stat().st_size != scene.stat().st_size:
        raise IOError("copied entry size mismatch")


if __name__ == "__main__":
    main()
