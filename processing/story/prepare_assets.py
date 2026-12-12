"""Prepare the local story assets from project photos, catalogue and gap table.

Run from any directory. Use --download to refresh published echogram thumbnails.
Original photos stay untouched. Network assets are recorded with URLs and hashes.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "site/assets"
PHOTO_CAPTIONS = {
    "IMG_8352": "On the water in Trondheim, from the project photo archive.",
    "IMG_8360": "The SINTEF OceanLab Munkholmen buoy in Trondheim Fjord.",
    "IMG_8365": "Moving the transducer assembly inside the buoy, before the moonpool installation.",
    "IMG_8370": "Ralph from SINTEF installing the transducer in the Munkholmen buoy's moonpool.",
    "IMG_8377": "Checking the instrument cabinet aboard the buoy.",
    "IMG_8382": "Electronics and cabling inside the instrument cabinet.",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--photos", type=Path, default=ROOT.parent / "munkholment_photos")
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    manifest = []
    for name, caption in PHOTO_CAPTIONS.items():
        source = args.photos / f"{name}.tiff"
        dest = ASSETS / "photos" / f"{name}.jpg"
        im = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
        im.thumbnail((2000, 2000), Image.Resampling.LANCZOS)
        im.save(dest, quality=87, optimize=True, progressive=True)
        manifest.append({"file": str(dest.relative_to(ROOT / 'site')), "source": f"munkholment_photos/{source.name}",
                         "source_sha256": sha(source), "sha256": sha(dest), "caption": caption,
                         "credit": "Project photos supplied by OceanStream; individual photographer unspecified",
                         "rights": "Supplied for this article; no separate public reuse licence asserted",
                         "transform": "EXIF orientation, RGB, maximum 2000 px, JPEG quality 87; no retouching"})
        if name == "IMG_8370":
            manifest[-1]["caption_source"] = "Identity and activity confirmed by the project owner on 9 October 2026."

    for day in ["2026-04-10", "2026-04-13"]:
        item = json.loads((ROOT / f"stac/{day}/item.json").read_text())
        for freq in [38, 200]:
            for stage in ["raw", "mvbs"]:
                candidates = [a for a in item["assets"].values()
                              if "thumbnail" in a.get("roles", [])
                              and a.get("oceanstream:variant") == stage
                              and a.get("oceanstream:colormap") == "ek500"
                              and a.get("oceanstream:channel", "").endswith(f"ES-{freq}-kHz")]
                assert len(candidates) == 1, (day, freq, stage)
                url = candidates[0]["href"]
                dest = ASSETS / "echograms" / f"{day}-{freq}-{stage}.png"
                if args.download:
                    request = urllib.parse.quote(url, safe=":/?=&%")
                    with urllib.request.urlopen(request, timeout=45) as response:
                        dest.write_bytes(response.read())
                if dest.exists():
                    Image.open(dest).verify()
                    manifest.append({"file": str(dest.relative_to(ROOT / 'site')), "source": url,
                                     "sha256": sha(dest), "licence": "CC0 1.0",
                                     "catalogue": f"stac/{day}/item.json", "transform": "None"})

    rows = list(csv.DictReader((ROOT / "outputs/ek80/ek80_recording_gaps.csv").open()))
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["type"]].append(float(row["duration_s"]))
    days = []
    for p in sorted((ROOT / "stac").glob("*/item.json")):
        day = p.parent.name
        item = json.loads(p.read_text())
        daily = [r for r in rows if r["gap_start_utc"].startswith(day)]
        days.append({"date": day, "pings": item["assets"]["short_pulse_sv"]["oceanstream:dims"]["ping_time"],
                     "pause_minutes": round(sum(float(r["duration_s"]) for r in daily if r["type"] == "pause") / 60, 2),
                     "outage_minutes": round(sum(float(r["duration_s"]) for r in daily if r["type"] == "outage") / 60, 2),
                     "outages": sum(r["type"] == "outage" for r in daily)})
    facts = {"position": [10.3722, 63.4575], "position_kind": "nominal mooring position; no GNSS track",
             "start": "2026-04-10T11:29:00Z", "end": "2026-04-14T00:25:00Z",
             "pings": sum(d["pings"] for d in days), "days": days,
             "gaps": {k: {"count": len(v), "seconds": round(sum(v), 2), "min_seconds": min(v), "max_seconds": max(v)}
                      for k, v in grouped.items()},
             "sources": ["outputs/ek80/ek80_recording_gaps.csv", "stac/YYYY-MM-DD/item.json", "metadata/zenodo.json"],
             "scope": "Gap durations are intervals between adjacent pings, as defined in the repository table; not an independent uptime estimate."}
    (ASSETS / "data/facts.json").write_text(json.dumps(facts, indent=2) + "\n")
    manifest_path = ASSETS / "data/asset-manifest.json"
    if manifest_path.exists():
        manifest.extend(a for a in json.loads(manifest_path.read_text())
                        if a["file"].startswith("assets/sensors/"))
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    shutil.copyfile(ROOT / "outputs/ek80/ek80_recording_gaps.csv", ASSETS / "data/recording-gaps.csv")
    print(json.dumps({"photos": len(PHOTO_CAPTIONS), "assets": len(manifest), "facts": facts}, indent=2))


if __name__ == "__main__":
    main()
