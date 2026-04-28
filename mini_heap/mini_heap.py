# BIG_NUMBERS = [
#     3748, 7250, 140, 7669, 5711, 2284, 3322, 6435, 8138, 6920, 9634, 7511,
#     5295, 5456, 7458, 5618, 102, 7747, 4638, 46, 4532, 1483, 944, 3542, 6641,
#     9091, 693, 836, 3099, 3385, 7798, 758, 8407, 4756, 8801, 3936, 5301, 5744,
#     6454, 1156, 7686, 5664, 2568, 6414, 3469, 2867, 8875, 6097, 2546, 4658,
#     7027, 9437, 755, 8536, 8186, 9539, 661, 6706, 265, 2254, 2402, 3355, 9141,
#     5091, 1727, 6739, 4599, 5599, 9007, 2925, 2894, 5333, 9586, 7409, 916,
#     6420, 8493, 9531, 5083, 5350, 3346, 1378, 6260, 3143, 7216, 684, 170, 6721,
#     418, 7013, 7729, 7484, 5355, 4850, 8073, 1389, 2084, 1856, 9740, 2747,
# ]


class MinHeap:
    def __init__(self, iterable):
        self.iterable = iterable
        self.mini = min(self.iterable)

    def __len__(self):
        return len(self.iterable)

    def peek(self):
        return self.mini

    def push(self, elem):
        return self.iterable.append(elem)

    def pop(self):
        #mini = min(self.iterable)
        self.iterable.remove(self.mini)
        return self.mini


numbers = [11, 322, 3, 199, 29, 7, 2, 18, 76, 4, 2, 47, 123]
heap = MinHeap(numbers)

# print(len(numbers))
print(len(heap))

heap.push(1)

#heap.pop()
# print(len(numbers))
# print(len(heap))

# print(len(numbers))
# print(len(heap))
print(numbers)
# print(heap.push(5))
# print(heap.pop())
# #4

print(heap.peek())




# #5
# print('LENGTH')
# print(len(heap))
#3

# heap = MinHeap([4, 7, 2, 3, 1, 11])
# print(heap.pop())
# #1
# print(heap.peek())
# #2
# print(heap.pop())
# #2
# print(heap.pop())
# #3