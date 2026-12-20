"""Victor, employee 14. Local, draft-only intake for Sam's F&M review."""
import sys
import json
import re


def review(data):
    if set(data) != {"tenant","source","task","count","candidates","repair"}:
        raise ValueError("unexpected fields")
    if (data["source"],data["tenant"],data["task"]) != ("sam","fm-near-me","mask_review"):
        raise ValueError("unsupported request")
    n, counts, repair = data["count"], data["candidates"], data["repair"]
    if type(n) is not int or n < 1 or set(counts) != {"vit_b","sam2","detail"}:
        raise ValueError("bad sample")
    if not isinstance(repair,list) or len(set(repair)) != len(repair) or any(
            not re.fullmatch("[A-Z0-9_-]{1,64}", s) for s in repair):
        raise ValueError("invalid list")
    if any(type(c) is not int or not 0 <= c <= n-len(repair) for c in counts.values()):
        raise ValueError("invalid counts")
    if sum(counts.values()) < n-len(repair):
        raise ValueError("inconsistent union")
    return dict(employee=14, agent="victor", status="draft", publish=False,
                manual_repairs=repair, inspect_full_resolution=n-len(repair),
                meets_preview_target=100*(n-len(repair)) >= 95*n)


if __name__ == "__main__":
    print(json.dumps(review(json.load(sys.stdin)), sort_keys=True))
