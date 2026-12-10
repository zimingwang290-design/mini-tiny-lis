"""Shortest LIS-length solver: reads /input/<id>.in, writes /output/<id>.out.

Patience algorithm: keep the smallest possible tail of an increasing
subsequence of each length; bisect_left keeps it strictly increasing,
so equal values never both count. O(N log N) per case.
"""
import bisect as B
import os

p = "/input/" + os.listdir("/input")[0]
d = list(map(int, open(p).read().split()))
i = 1
o = []
for _ in range(d[0]):
    n = d[i]
    i += 1
    a = []
    for v in d[i:i + n]:
        j = B.bisect_left(a, v)
        if j == len(a):
            a.append(v)
        else:
            a[j] = v
    i += n
    o.append(str(len(a)))
open(p.replace("/input/", "/output/")[:-2] + "out", "w").write("\n".join(o) + "\n")
# Golfed second draft, 2026-12-10: same algorithm, tighter source for the size score.
