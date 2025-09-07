import math

def euclidean_distance(coord1, coord2):
    return round(math.sqrt((coord1[0] - coord2[0]) ** 2 + (coord1[1] - coord2[1]) ** 2))

def read_tsplib_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    # Find the index where NODE_COORD_SECTION starts
    node_coord_index = lines.index('NODE_COORD_SECTION\n')
    num_cities = int(lines[3].split()[-1])
    
    # Read city coordinates
    cities = []
    for line in lines[node_coord_index + 1:]:
        if line.strip() == 'EOF':
            break
        parts = line.split()
        cities.append((float(parts[1]), float(parts[2])))
    
    return cities

def create_distance_matrix(cities):
    num_cities = len(cities)
    dist_matrix = [[0] * num_cities for _ in range(num_cities)]
    for i in range(num_cities):
        for j in range(num_cities):
            dist_matrix[i][j] = euclidean_distance(cities[i], cities[j])
    return dist_matrix

def main():
    filename = 'eli76.tsp'  # Update with your TSPLIB file path
    cities = read_tsplib_file(filename)
    distance_matrix = create_distance_matrix(cities)
    
    # Print strict upper triangle of distance matrix
    for i in range(len(distance_matrix)):
        for j in range(i + 1, len(distance_matrix)):
            print(distance_matrix[i][j], end=",")
        print()

if __name__ == '__main__':
    main()
