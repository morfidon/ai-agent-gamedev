"""Read a local manifest and summarize comparable pixel counts only."""
import argparse
import json
from pathlib import Path


def area(size):
    if not isinstance(size, list) or len(size) != 2 or any(
        type(n) is not int or n <= 0 for n in size
    ):
        raise ValueError("Expected two positive integer dimensions")
    return size[0] * size[1]


def summarize(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON array")
    seen = set()
    source = runtime = smaller = larger = 0
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Each row must be an object")
        if row.get("source_size") is None or row.get("runtime_size") is None:
            continue
        key = row.get("runtime")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("Expected a unique runtime path per comparable row")
        seen.add(key)
        before, after = area(row["source_size"]), area(row["runtime_size"])
        source += before
        runtime += after
        smaller += after < before
        larger += after > before
    return dict(compared=len(seen), skipped=len(rows)-len(seen), smaller=smaller,
                larger=larger, unchanged_area=len(seen)-smaller-larger,
                source_pixels=source, runtime_pixels=runtime,
                pixel_reduction_pct=round(100*(source-runtime)/source, 2) if source else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(args.manifest.read_text(encoding="utf-8-sig"))), indent=2))
