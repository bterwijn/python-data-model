
from traveling_salesman import TravelingSalesman
import random

class HillClimber:

    @staticmethod
    def do_runs(map, nr_runs, convergence) -> TravelingSalesman:
        best_distance = None
        best_salesman = None
        for r in range(nr_runs):
            salesman = HillClimber.do_run(map, convergence)
            distance = salesman.get_distance()
            print(f'run {r}: distance = {distance}')
            if best_distance is None or distance < best_distance:
                best_distance = salesman.get_distance()
                best_salesman = salesman.copy()
                best_salesman.visualize()
        return best_salesman

    @staticmethod
    def do_run(map, convergence) -> TravelingSalesman:
        not_improved = 0
        salesman = TravelingSalesman(map)
        salesman.random_order()
        while not_improved < convergence:
            prev_distance = salesman.get_distance()
            i = random.randint(0, len(salesman)-1)
            j = random.randint(0, len(salesman)-1)
            salesman.swap_cities(i, j)
            new_distance = salesman.get_distance()
            if new_distance < prev_distance:
                not_improved = 0
            else:
                salesman.swap_cities(i, j)  # swap back if no improvement
                not_improved += 1
        return salesman