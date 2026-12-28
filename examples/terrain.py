"""Synthetic trace of an equal-size terrain cache. No game files are used."""

from collections import OrderedDict

ROUTE = [("A", 0), ("B", 0), ("C", 0), ("B", 0), ("A", 0), ("A", 1)]


def replay(limit, include_revision=True):
    cache = OrderedDict()
    output = []
    builds = 0
    for tile, revision in ROUTE:
        key = (tile, revision) if include_revision else tile
        if key in cache:
            cache.move_to_end(key)
            value = cache[key]
        else:
            builds += 1
            value = (tile, revision)
            if limit:
                cache[key] = value
                if len(cache) > limit:
                    cache.popitem(last=False)
        output.append(value)
    return output, builds


def main():
    for limit, expected in [(0, 6), (2, 5), (3, 4)]:
        output, builds = replay(limit)
        if output != ROUTE or builds != expected:
            raise AssertionError((limit, output, builds))
        print(f"limit={limit} builds={builds} hits={len(ROUTE) - builds}")
    stale, _ = replay(3, include_revision=False)
    differences = [i for i, pair in enumerate(zip(ROUTE, stale), 1)
                   if pair[0] != pair[1]]
    if differences != [6]:
        raise AssertionError(differences)
    print("Negative control: stale terrain detected at step 6")


if __name__ == "__main__":
    main()
