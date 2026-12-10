# Notes for the Tiny LIS entry

- The contest: main.py reads the only file in /input (<id>.in) and writes /output/<id>.out with one LIS length per test case; the smallest compressed source that passes every hidden test wins.
- Algorithm: patience / smallest-tails with bisect_left. Keeping the smallest possible tail for each subsequence length gives the LIS length in O(N log N); bisect_left (not right) is what makes it strictly increasing, so equal values never both count — 7 7 7 7 7 answers 1.
- The whole input is parsed in one split-and-map pass, then each case is consumed by index, so a 50,000-number case costs one slice copy and N binary searches — far inside the 4-second cap.
- The output name is derived from the input name: the /input/ prefix is swapped for /output/ and the trailing "in" becomes "out", keeping the same <id>.
- Verified locally against a brute-force O(N^2) reference on random small cases, equal-value runs, strictly increasing/decreasing sequences, 32-bit extremes, and a 50,000-number performance case.
