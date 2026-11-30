import math
import random

from typing import List

from src.algorithms_runner.random_array_runner import RandomArrayRunner

class AlgorithmBWorstCase(RandomArrayRunner): # We inherit from RandomArrayRunner since we want to run the algorithm multiple times
    def __init__(self):
        super().__init__()
        self._pair_letter = 'P'
        self._empty_pair_lettter = 'E'
    
    def _create_array(self, n, seed):
        array = list(range(0, n))
        # for i in range(math.floor(len(array) / 2)):
        #     value = array[1]
        #     array[i] = array[len(array) - 1 - i]
        #     array[len(array) - 1 - i] = value
        # print(seed)
        # random.seed(seed)
        # numbers_array = list(range(1,n+1))
        # random.shuffle(numbers_array)
        # array[0] = 1
        # array[1] = 0
        # return self._worst_case_algorithm_c(n)

        random.seed(seed)
        # Since we use indexes to find the start the start of each pair, the array length we use for calculations should be even
        pairs_amount = 1
        pairs_order_array = [self._pair_letter] * pairs_amount + [self._empty_pair_lettter] * (math.floor(n/2) - pairs_amount)
        random.shuffle(pairs_order_array)
        
        # Get the pairs start indexes
        pairs_starts = [i for i, val in enumerate(pairs_order_array) if val == self._pair_letter]
        # Create a numbers array in the size of n
        numbers_array = list(range(1, n+1))
        
        # Get the pairs values from the values array itself
        pairs = [(numbers_array[i], numbers_array[i+1]) for i in pairs_starts]
        random.shuffle(pairs)

        print(pairs_starts)
        # Put back the shuffled pairs into the numbers array
        for i, (first_value, second_value) in zip(pairs_starts, pairs):
            numbers_array[i] = first_value
            numbers_array[i+1] = second_value

        return numbers_array

    def _worst_case_algorithm_c(self, n) -> List[int]:
        array = list(range(0, n))
        for i in range(math.floor(len(array) / 2)):
                    value = array[1]
                    array[i] = array[len(array) - 1 - i]
                    array[len(array) - 1 - i] = value

        return array