from collections.abc import Sequence


class SequenceZip(Sequence):
    def __init__(self, *my_tuple):
        self.my_tuple = my_tuple
        self.index = 0
        self.item_len = len(tuple([(self.my_tuple[ind][self.index]) for ind, _ in enumerate(self.my_tuple)]))

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.my_tuple):
            self.result = tuple([(self.my_tuple[ind][self.index]) for ind, _ in enumerate(self.my_tuple)])
            self.index += 1
            self.item_len = len(self.result)
            return self.result
        else:
            raise StopIteration

    def __getitem__(self, index):
        if index > self.item_len or (index * -1) > self.item_len:
            raise IndexError
        if index < 0:
            if self.item_len == 3:
                item = tuple([(self.my_tuple[ind][index + self.item_len]) for ind, _ in enumerate(self.my_tuple)])
                return item
            item = tuple([(self.my_tuple[ind][index]) for ind, _ in enumerate(self.my_tuple)])
            return item
        item = tuple([(self.my_tuple[ind][index]) for ind, _ in enumerate(self.my_tuple)])
        return item

    def __len__(self):
        return min([len(g) for g in self.my_tuple])

    def __repr__(self):
        return f"SequenceZip{self.my_tuple}"

    def __eq__(self, other):
        if isinstance(other, SequenceZip):
            return self.my_tuple == other.my_tuple
        return NotImplemented


seq1 = SequenceZip([1, 2, 3], [4, 5, 6], [7, 8, 9])
seq2 = SequenceZip([1, 2, 3], [4, 5, 6], [7, 8, 9, 0])
seq3 = SequenceZip([1, 2, 3], [4, 5, 4], [7, 8, 9, 0])
#
print(seq1 == seq2)
# print(seq1 == list(seq2))
# print(seq1 == seq3)

# print("________________"*5)
# for i in seq1:
#     print(i)
# print("________________"*5)
# for h in seq2:
#     print(h)
# print("________________"*5)
# print(seq1[2][-1])
# print(seq2[2][-1])
# print("________________"*5)
# print(len(seq2[-1][0]))


# seq = SequenceZip(range(5), [1, 2, 4], 'hello there')
# print(seq[len(seq) - 1])
# print(seq[-1])
# print(seq[-5])
# print("_____"*30)
# # print(f"{len(seq)}")
# many_large_sequences = [range(100000) for _ in range(100)]
# seq2 = SequenceZip(*many_large_sequences)
# # (seq2[-1], (99999,) * 100)
# print(seq2[-1])
# # print(len(seq2))
# print(seq2[99999])
