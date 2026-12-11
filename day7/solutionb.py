import sys
from collections import defaultdict
import copy
from pprint import pprint

dependencies = defaultdict(list)

locations = {}
aliases = {}

def parse_string_coords(coords_str):
    coords = coords_str.split(",")
    return (int(coords[0]), int(coords[1]))

def parse_string_coords_reverse(coords_str):
    coords = parse_string_coords(coords_str)
    return (-coords[0], -coords[1])

for line in sys.stdin:
    line = line.strip().split(" ") 
    if "at" in line:
        locations[line[0]] = parse_string_coords(line[-1])
    if "from" in line:
        dependencies[line[-1]].append((line[0], parse_string_coords(line[2])))
        dependencies[line[0]].append((line[-1], parse_string_coords_reverse(line[2])))
    if "between" in line:
        dependencies[line[3]].append((line[0], line[5], "between"))
        dependencies[line[5]].append((line[0], line[3], "between"))
        dependencies[line[0]].append((line[3], line[5], "anti-between"))

for dep_key, dep_value in dependencies.items():
    if len(dep_value) > 1:
        for i in range(0, len(dep_value)):
            if "anti-between" in dep_value[i]:
                for j in range(i + 1, len(dep_value)):
                    if "anti-between" in dep_value[j]:
                        idx = dep_value[j].index(dep_value[i][0]) if dep_value[i][0] in dep_value[j] else None
                        if idx:
                            aliases[dep_value[j][idx]] = dep_value[i][0]
                        else:
                            idx = dep_value[j].index(dep_value[i][1]) if dep_value[i][1] in dep_value[j] else None
                            if idx:
                                aliases[dep_value[j][idx]] = dep_value[i][0]

            elif "between" in dep_value[i]:
                for j in range(i + 1, len(dep_value)):
                    if "between" in dep_value[j]:
                        idx = dep_value[j].index(dep_value[i][0]) if dep_value[i][0] in dep_value[j] else None
                        if idx:
                            aliases[dep_value[j][idx]] = dep_value[i][0]
                        else:
                            idx = dep_value[j].index(dep_value[i][1]) if dep_value[i][1] in dep_value[j] else None
                            if idx:
                                aliases[dep_value[j][idx]] = dep_value[i][0]

            elif "from" in dep_value[i]:
                for j in range(i + 1, len(dep_value)):
                    if "from" in dep_value[j]:
                        if dep_value[i][1] in dep_value[j]:
                            aliases[dep_value[j][0]] = dep_value[i][0]

for old_name, new_name in aliases.items():
    if old_name in locations:
        if new_name not in locations:
            locations[new_name] = locations[old_name]
        del locations[old_name]
    if old_name in dependencies:
        if new_name in dependencies:
            dependencies[new_name].extend(dependencies[old_name])
            dependencies[new_name] = list(dict.fromkeys(dependencies[new_name]))
        del dependencies[old_name]

for dep_key, dep_value in dependencies.items():
    for i, d in enumerate(dep_value):
        if "anti-between" in d:
            if d[0] in aliases:
                dependencies[dep_key][i] = (aliases[d[0]], d[1], d[2])
            if d[1] in aliases:
                dependencies[dep_key][i] = (d[0], aliases[d[1]], d[2])
        if "between" in d:
            if d[0] in aliases:
                dependencies[dep_key][i] = (aliases[d[0]], d[1], d[2])
            if d[1] in aliases:
                dependencies[dep_key][i] = (d[0], aliases[d[1]], d[2])
        if "from" in d:
            if d[0] in aliases:
                dependences[dep_key][i] = (aliases[d[0]], d[1])
        
pprint(dependencies)

def handle_dependency(dep, location):
    if "anti-between" in dep:
        if dep[0] in locations and dep[1] in locations:
            return
        if dep[1] in locations:
            locations[dep[0]] = (2 * location[0] - locations[dep[1]][0], 2 * location[1] - locations[dep[1]][1]) 
        elif dep[0] in locations:
            locations[dep[1]] = (2 * location[0] - locations[dep[0]][0], 2 * location[1] - locations[dep[0]][1]) 
        else:
            return
    elif "between" in dep:
        if dep[1] not in locations:
            return
        if dep[0] and dep[1] in locations:
            return
        other_location = locations[dep[1]]
        midpoint = (int((location[0] + other_location[0]) * 0.5), int((location[1] + other_location[1]) * 0.5))
        locations[dep[0]] = midpoint
    else:
        if dep[0] in locations:
            return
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

print(locations["X"])
