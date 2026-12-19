
class TimeMap:

    def __init__(self):
        self.d = {}
    # key : [[a, b, c], [1, 2, 3]]
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = [[], []]
        self.d[key][0].append(value)
        self.d[key][1].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ''
        
        l, r  = 0, len(self.d[key][1])

        while r - l > 1:
            m = (l + r) // 2

            if self.d[key][1][m] <= timestamp:
                l = m
            else:
                r = m

        return self.d[key][0][l] if timestamp >= self.d[key][1][l]  else ''
