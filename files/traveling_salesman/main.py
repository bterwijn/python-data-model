

from map import Map
from traveling_salesman import TravelingSalesman
from hill_climber import HillClimber

def main():
    map = Map()
    map.load_from_file('map.txt')
    print(map)  # print the map with cities and coordinates

    nr_runs = 1000
    convergence = 300
    salesman = HillClimber.do_runs(map, nr_runs, convergence)
    print(salesman)  # print the best traveling salesman found by hill climbing

if __name__ == "__main__":
    main()
