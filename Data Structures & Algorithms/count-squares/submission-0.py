class CountSquares:

    def __init__(self):
        self.points = {}
        self.freqs = {}

    def add(self, point: List[int]) -> None:
        r, c = point
        if not r in self.points:
            self.points[r] = set()
        self.points[r].add(c)
        self.freqs[(r, c)] = 1 + self.freqs.get((r, c), 0)
        

    def count(self, point: List[int]) -> int:
        count = 0
        countR, countC = point
        if not countR in self.points:
            return count
        for c in self.points[countR]:
            dist = abs(c - countC)
            if not dist:
                continue
            for r in [countR + dist, countR - dist]:
                if not r in self.points:
                    continue
                if c in self.points[r] and countC in self.points[r]:
                    count += (self.freqs[(countR, c)] * self.freqs[(r, c)] * self.freqs[(r, countC)])
        return count
        
