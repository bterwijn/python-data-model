import random
import copy 

class TravelingSalesman:
    def __init__(self, map):
        self.map = map
        self.order = []
        self.distance = None

    def __repr__(self):
        return f"""TravelingSalesman
order : {self.order}
distance: {self.distance}
        """

    def __len__(self):
        return len(self.order)

    def copy(self):
        salesman_copy = copy.copy(self)  # shallow copy
        salesman_copy.order = self.order.copy()  # copy the order list
        # but share the map, as it's not changing
        return salesman_copy  # return the new object

    def random_order(self):
        self.order = list(self.map.get_cities())
        random.shuffle(self.order)  # shuffle the order of cities randomly
        self.distance = self.calculate_distance()  # calculate the distance for the new order

    def get_distance(self):
        return self.distance  # return the total distance of the current order

    def calculate_distance(self):
        total_distance = 0
        nr_cities = len(self.order)
        for i, city1 in enumerate(self.order):
            city2 = self.order[(i+1)%nr_cities] # next city
            total_distance += self.map.get_distance(city1, city2)
        return total_distance

    def distance_to_from(self, i):
        nr_cities = len(self.order)
        to_i = self.order[(i-1) % nr_cities]
        from_i = self.order[(i+1) % nr_cities]
        to_dist = self.map.get_distance(to_i, self.order[i]) 
        from_dist = self.map.get_distance(self.order[i], from_i)
        return to_dist + from_dist

    def swap_cities(self, i, j):
        if i == j:
            return  # no need to swap if the indices are the same
        self.distance -= self.distance_to_from(i)
        self.distance -= self.distance_to_from(j)
        self.order[i], self.order[j] = self.order[j], self.order[i]
        self.distance += self.distance_to_from(i)
        self.distance += self.distance_to_from(j)

    def visualize(self, filename="TSP.svg"):
        from xml.sax.saxutils import escape
        points = [(city, *self.map.locations[city]) for city in self.order]
        elements = []
        for i, (city, x, y) in enumerate(points):
            _, prev_x, prev_y = points[i - 1]  # i == 0 wraps to the last city, closing the tour
            elements.append(f'<line x1="{prev_x}" y1="{prev_y}" x2="{x}" y2="{y}" stroke="black"/>')
        for city, x, y in points:
            elements.append(f'<circle cx="{x}" cy="{y}" r="5" fill="red"/>')
            elements.append(f'<text x="{x + 10}" y="{y}">{escape(str(city))}</text>')
        margin = 50  # room for the city labels
        xs = [x for _, x, _ in points] or [0]
        ys = [y for _, _, y in points] or [0]
        min_x, min_y = min(xs) - margin, min(ys) - margin
        width, height = max(xs) - min_x + 2 * margin, max(ys) - min_y + 2 * margin
        with open(filename, "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min_x} {min_y} {width} {height}">\n')
            f.write("\n".join(elements))
            f.write("\n</svg>\n")
