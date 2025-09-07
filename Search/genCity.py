import random
import math

def generate_cities(num_cities, min_distance):
    cities = []
    while len(cities) < num_cities:
        city = (random.uniform(-1000, 1000), random.uniform(-1000, 1000))
        if all(calculate_distance(city, existing_city) >= min_distance for existing_city in cities):
            cities.append(city)
    return cities

def calculate_distance(city1, city2):
    return round(math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2))

def generate_distances(cities):
    distances = {}
    for i in range(len(cities)):
        for j in range(len(cities)):
            distance = calculate_distance(cities[i], cities[j])
            distances[(i, j)] = distance
    return distances

def print_full_distance_matrix(distances, num_cities):
    for i in range(num_cities):
        for j in range(num_cities):
            print(distances[(i, j)], end=",")
        print()

if __name__ == "__main__":
    num_cities = 100
    min_distance = 100  # Minimum distance between cities
    cities = generate_cities(num_cities, min_distance)
    distances = generate_distances(cities)
    print_full_distance_matrix(distances, num_cities)
