"""Tiny LIS: strictly increasing subsequence length per test case.

Patience sorting with bisect_left: tails[k] is the smallest possible
tail of an increasing subsequence of length k+1, so len(tails) is
the answer. bisect_left keeps it strictly increasing (equal values
replace, never extend). Reads the only file in /input, writes the
matching .out in /output; all I/O is guarded so it never crashes.
"""
import os
from bisect import bisect_left as bl
from glob import glob


def solve(data):
    a = list(map(int, data.split()))  # fast bulk parse
    out, p = [], 1
    for _ in range(a[0] if a else 0):
        n, t = a[p], []
        for x in a[p + 1:p + 1 + n]:
            i = bl(t, x)
            if i == len(t):
                t.append(x)
            else:
                t[i] = x
        p += n + 1
        out.append(str(len(t)))
    return "\n".join(out)


def main():
    try:
        src = sorted(glob("/input/*"))[0]
        dst = "/output/" + os.path.splitext(os.path.basename(src))[0] + ".out"
        with open(src, "rb") as f:
            ans = solve(f.read())
        os.makedirs("/output", exist_ok=True)
        with open(dst, "w") as f:
            f.write(ans + "\n")
        print(ans)
    except Exception as e:
        print("error:", e)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
