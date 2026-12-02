from collections import defaultdict
# distance_map[start][end] = distance
distance_map = {}

directions = open("input", 'r').readline().strip()
print(directions)

waypoints = list("roygbv")
cycle_len = len(waypoints)
waypoint_dists = list(zip(waypoints, list(range(cycle_len))))

for start_point in waypoint_dists:
    start, start_dist = start_point
    distance_map[start] = {}
    for end_point in waypoint_dists:
        end, end_dist = end_point
        distance_map[start][end] = end_dist - start_dist 
        if end_dist > start_dist:
            distance_map[start][end] = end_dist - start_dist 
        else:
            distance_map[start][end] = end_dist - start_dist + cycle_len


print(distance_map)

pos = 'r'
sum = 0
for w in directions:
    print(w)
    sum += distance_map[pos][w]
    pos = w

print(sum)

# Part 2

# Greedy Algorithm? 

directions_count = defaultdict(int)

for w in directions:
    directions_count[w] += 1

sum = 1 # will always start from r -> r 
for w in reversed(waypoints):
    sum += (directions_count[w] - 1) * 6
    sum += 5 
    
print(sum)
