## array of integers [a1, a2, ..., an]
## integer k. number of segments splice in continguous array.
## cost of splicing, sum of all integers in teh segments squared + base cost of operation = c.

## C(l, r) = sum(a[i] for i in range(l, r+1))^2
## minimize total cost


import bisect


class Line:
    def __init__(self, m: float, c: float):
        self.m = m
        self.c = c

    def lineOutput(self, x: float) -> float:
        return self.m * x + self.c


class LiChaoTree:
    """we now create the discretised tree"""

    def __init__(self, xs: list[float]):
        self.xs: list = sorted(set(xs))
        self.n = len(self.xs)
        self.tree: list[Line | None] = [None] * (4 * self.n)

    def _eval(self, line: Line, idx: int) -> float:
        return line.lineOutput(self.xs[idx])

    def _addLine(self, node: int, l: int, r: int, newLine: Line):
        mid = (l + r) // 2
        curr = self.tree[node]

        if curr is None:
            self.tree[node] = newLine
            return

        isNewMidMin: bool = self._eval(newLine, mid) < self._eval(curr, mid)

        if isNewMidMin:
            self.tree[node], newLine = newLine, curr  ## keep better line at mid

        if l == r:
            return

        isNewLeftMin: bool = self._eval(newLine, l) < self._eval(self.tree[node], l)
        isNewRightMin: bool = self._eval(newLine, r) < self._eval(self.tree[node], r)

        if (not isNewLeftMin) and (not isNewRightMin):
            return  ## the new line is above the current line in all levels.

        if isNewLeftMin:
            self._addLine(node * 2, l, mid, newLine)
        elif isNewRightMin:
            self._addLine(node * 2 + 1, mid + 1, r, newLine)

    def addLine(self, line: Line):
        self._addLine(1, 0, self.n - 1, line)

    def _query(self, node: int, l: int, r: int, idx: int) -> float:
        if node >= len(self.tree) or self.tree[node] is None:
            return float("inf")

        res = self._eval(self.tree[node], idx)
        if l == r:
            return res

        mid = (l + r) // 2
        if idx <= mid:
            return min(res, self._query(node * 2, l, mid, idx))
        else:
            return min(res, self._query(node * 2 + 1, mid + 1, r, idx))

    def query(self, x: float) -> float:

        idx = bisect.bisect_left(self.xs, x)
        if idx == len(self.xs):
            idx -= 1
        return self._query(1, 0, self.n - 1, idx)


class findMinSolution:

    def createLine(self, prefixSumJ: float, dpElement: float) -> Line:
        m = -2 * prefixSumJ
        c = dpElement + prefixSumJ**2
        return Line(m, c)

    def solve(self, k: int, arr: list[int]):
        N: int = len(arr)
        dpArr: list[list[float]] = [[float("inf")] * N for _ in range(k)]

        prefixSum: list = arr.copy()
        for i in range(1, N):
            prefixSum[i] += prefixSum[i - 1]

        ##initialise the numberOfSegments = 1 array
        for i in range(N):
            dpArr[0][i] = prefixSum[i] ** 2

        for kTmp in range(1, k):

            lct = LiChaoTree(prefixSum)
            for idx in range(N):
                x = prefixSum[idx]
                if idx > 0:
                    dpArr[kTmp][idx] = lct.query(x) + (x) ** 2

                newLine = self.createLine(
                    dpElement=dpArr[kTmp - 1][idx], prefixSumJ=prefixSum[idx]
                )
                lct.addLine(newLine)
        return dpArr[k - 1][-1]


if __name__ == "__main__":

    n = 5
    k = 2
    c = 0
    arr = [1, -2, 3, 4, -1]
    dp_res = findMinSolution().solve(k, arr)
    sol = dp_res + k * c
    print(sol)
