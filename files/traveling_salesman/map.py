import math
from functools import cache

class Map:

    def __init__(self):
        self.locations = {} # dictionary to hold city and coordinate

    def __repr__(self):
        s = ''
        for city, coord in self.locations.items():
            s += f'{city}: {coord}\n'
        return s

    def load_from_file(self, filename):
            with open(filename, 'r') as f:
                for line in f:
                    value = line.strip().split(',')  # split line into city and coordinates
                    if len(value) == 3:
                        city, x, y = value
                        self.add_city(city, (float(x), float(y)))  # add city and its coordinates to the map

    def get_cities(self):
        return list(self.locations.keys())  # return a list of city names

    def add_city(self, city, coord):
        self.locations[city] = coord  # add city and its coordinate to the dictionary

    @cache  # compute ones, and cache the results for future calls
    def get_distance(self, city1, city2):
        coord1 = self.locations[city1]  # get coordinates of city1
        coord2 = self.locations[city2]  # get coordinates of city2
        dist = math.sqrt((coord1[0] - coord2[0]) ** 2 + 
                         (coord1[1] - coord2[1]) ** 2)  # calculate Euclidean distance
        dist = round(dist * 1000, 2)  # convert to meters and round to 2 decimals
        return dist
