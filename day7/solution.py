import sys
from collections import defaultdict
import copy

dependencies = defaultdict(list)

locations = {}

def parse_string_coords(coords_str):
    coords = coords_str.split(",")
    return (int(coords[0]), int(coords[1]))

for line in sys.stdin:
    line = line.strip().split(" ") 
    if "at" in line:
        locations[line[0]] = parse_string_coords(line[-1])
    if "from" in line:
        dependencies[line[-1]].append((line[0], parse_string_coords(line[2])))
    if "between" in line:
        dependencies[line[3]].append((line[0], line[5], "between"))
        dependencies[line[5]].append((line[0], line[3], "between"))


def handle_dependency(dep, location):
    if "between" in dep:
        if dep[1] not in locations:
            return
        other_location = locations[dep[1]]
        midpoint = (int((location[0] + other_location[0]) * 0.5), int((location[1] + other_location[1]) * 0.5))
        locations[dep[0]] = midpoint
    else:
        operation = dep[1]
        locations[dep[0]] = (location[0] + operation[0], location[1] + operation[1]) 

    more_deps = dependencies.get(dep[0])
    if not more_deps:
        return
    for another_dep in more_deps:
        handle_dependency(another_dep, locations[dep[0]])

starting_locations = copy.deepcopy(locations)
    
for point, location in starting_locations.items():
    deps = dependencies.get(point)
    if not deps:
        continue
    for dep in deps:
        handle_dependency(dep, location)

print(locations["BGVHT"])
print(locations["X"])
