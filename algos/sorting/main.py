import time
import seaborn as sns
import matplotlib.pyplot as plt
#from bubble_sort import bubble_sort
#from bucket_sort import bucket_sort
#from insert_sort import insertion_sort
from merge_sort import merge_sort

class Measurer:
    """Measurer class measures speed of a sorting algorithm and visualizes it.
        Attributes:
            1. sorting_algorithm
    """
    def __init__(self, sorting_algorithm):
        self.sorting_algorithm = sorting_algorithm
        self.visualize()

    def generate_array(self, amt):
        array = [num for num in range(1, 20)] * amt
        return array

    def sorting(self, amt):
        arr = self.generate_array(amt)
        return self.sorting_algorithm(arr)

    def time_measure(self, amt):
        start_time = time.time()
        self.sorting(amt)
        end_time = time.time()
        elapsed_time = end_time - start_time
        return elapsed_time

    def visualize(self):
        labels = ['10', '100', '300']
        elapsed_times = [self.time_measure(10), self.time_measure(100), self.time_measure(300)]
        sns.barplot(x=labels, y=elapsed_times)
        plt.ylabel('Elapsed Time (seconds)')
        plt.title('Comparison of Elapsed Times')
        plt.show()


Measurer(merge_sort)