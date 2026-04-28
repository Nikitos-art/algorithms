class User:
    scale = [-8, -7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8]
    scale_counter = 0

    def __init__(self, rank=scale[0], progress=0):
        self.rank = rank
        self.progress = progress

    def inc_progress(self, n):
        if n not in self.scale:
            raise Exception
        else:
            if self.rank == n:
                self.progress += 3
            if n < 0 < self.rank:
                if self.rank + n == 0:
                    n += 1
            if n + 1 == self.rank:
                self.progress += 1
            if self.rank > n > 0 and self.rank - n >= 2:
                self.progress += 0
            if self.rank == 8:
                self.progress = 0
            if self.rank < n:
                if n < 0:
                    self.progress += 10 * (self.rank - n) * (self.rank - n)
                if n > 0 > self.rank:
                    self.progress += 10 * (-1 * (self.rank - n + 1)) * (-1 * (self.rank - n + 1))
                if n > 0 and self.rank > 0:
                    self.progress += 10 * (-1 * (self.rank - n)) * (-1 * (self.rank - n))
            while self.progress >= 100:
                print(f"Progress {self.progress} Rank {self.rank} ScaleCounter {self.scale_counter}")
                self.progress -= 100
                self.scale_counter += 1
                self.rank = self.scale[self.scale_counter]
                if self.rank == 8:
                    self.progress = 0
                    break
                if self.progress < 100:
                    break


user = User()
user.inc_progress(1)
print(f"***** Progress {user.progress} *** Rank: {user.rank} *******")