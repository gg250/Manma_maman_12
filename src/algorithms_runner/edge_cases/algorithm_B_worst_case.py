from src.algorithms_runner.random_array_runner import RandomArrayRunner

class AlgorithmBWorstCase(RandomArrayRunner): # We inherit from RandomArrayRunner since we want to run the algorithm multiple times
    def _create_array(self, n, seed):
        array = list(range(0, n))
        array[0] = 1
        array[1] = 0
        # for i in range(0, n, 2):
        #     value = array[i+1]
        #     array[i+1] = array[i]
        #     array[i] = value

        return array