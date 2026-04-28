### Step 1 - check if there are overlaps

def sumIntervals(intervals):
    res = 0
    overlap = False
    i = 0
    while intervals:
        pass
    return res


print(sumIntervals([
    [1, 2],
    [6, 10],
    [11, 15]
]))

# sumIntervals( [
#    [1, 2],
#    [6, 10],
#    [11, 15]
# ] ) => 9
#
# sumIntervals( [
#    [1, 4],
#    [7, 10],
#    [3, 5]
# ] ) => 7
#
# sumIntervals( [
#    [1, 5],
#    [10, 20],
#    [1, 6],
#    [16, 19],
#    [5, 11]
# ] ) => 19
#
# sumIntervals( [
#    [0, 20],
#    [-100000000, 10],
#    [30, 40]
# ] ) => 100000030
