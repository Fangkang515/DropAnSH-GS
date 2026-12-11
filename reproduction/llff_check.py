"""Prepare a baseline LLFF split and check single-scene RGB PSNR.

split reads a text file of registered image filenames (one per line).
score reads matching 8-bit RGB PNG files named <camera-stem>.png in each folder.
Both commands write JSON to stdout. No model, GPU or images are downloaded.
"""
import argparse
import json
import math
from pathlib import Path
from statistics import fmean

REFERENCE = "DCVL-3D/DropGaussian_release@c13da4aaddfed432fb556fdcf5d1d028b967ada8"

def split(names, count):
    if count not in (3, 6, 9):
        raise ValueError("Choose 3, 6 or 9 training views.")
    if any(Path(n).name != n or len(n.split(".")) != 2 or not Path(n).stem for n in names):
        raise ValueError("Use plain registered filenames with a single extension.")
    names = sorted(names, key=lambda n: Path(n).stem)
    if len({Path(n).stem for n in names}) != len(names):
        raise ValueError("Camera stems must be unique.")
    test = names[::8]
    pool = [n for i, n in enumerate(names) if i % 8]
    if len(pool) < count:
        raise ValueError("Too few registered cameras for this split.")
    train = [pool[round(i * (len(pool) - 1) / (count - 1))] for i in range(count)]
    return dict(reference=REFERENCE, views=count, registered=names, train=train, test=test)

def compare(manifest, pred, gt):
    from PIL import Image, ImageChops
    expected = split(manifest["registered"], manifest["views"])
    if expected != manifest:
        raise ValueError("Split manifest differs from the stated reference rule.")
    files = [Path(n).stem + ".png" for n in manifest["test"]]
    for directory in (pred, gt):
        actual = {p.name for p in directory.iterdir() if p.is_file() and p.suffix.lower()==".png"}
        if actual != set(files):
            raise ValueError(f"{directory}: PNG names must match the complete held-out set.")
    rows = []
    for name in files:
        with Image.open(pred/name) as a, Image.open(gt/name) as b:
            if a.mode != "RGB" or b.mode != "RGB" or a.size != b.size or a.format!="PNG" or b.format!="PNG":
                raise ValueError(f"{name}: expected two RGB PNGs of the same size.")
            hist = ImageChops.difference(a,b).histogram()
            mse = sum(n * ((v % 256) ** 2) for v,n in enumerate(hist))/(3*a.width*a.height)
            value = 10 * math.log10(255**2/mse) if mse else "Infinity"
            rows.append(dict(image=name, psnr_db=value))
    mean = "Infinity" if any(r["psnr_db"]=="Infinity" for r in rows) else fmean(r["psnr_db"] for r in rows)
    return dict(unit="dB", aggregation="mean of per-image RGB PSNR, one scene and run", per_image=rows, mean_psnr_db=mean)

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="operation",required=True)
    p = sub.add_parser("split"); p.add_argument("camera_list",type=Path); p.add_argument("--views",type=int,choices=(3,6,9),default=3)
    p = sub.add_parser("score"); p.add_argument("manifest",type=Path); p.add_argument("pred",type=Path); p.add_argument("gt",type=Path)
    a = cli.parse_args()
    try:
        if a.operation=="split":
            data=split([s.strip() for s in a.camera_list.read_text().splitlines() if s.strip()],a.views)
        else:
            data=compare(json.loads(a.manifest.read_text()), a.pred, a.gt)
        print(json.dumps(data,indent=2,allow_nan=False))
    except (OSError,ValueError,KeyError,ImportError,TypeError) as exc:
        cli.exit(2,f"Error: {exc}\n")

if __name__=="__main__":
    main()
