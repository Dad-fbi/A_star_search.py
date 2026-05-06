import heapq

# 1. Map data
graph = {
    "Disaneng": ["Mahikeng", "Madibogo"],
    "Mahikeng": ["Disaneng", "Mmabatho", "Slurry", "Bakerville", "Madibogo"],
    "Mmabatho": ["Mahikeng", "Slurry"],
    "Slurry": ["Mahikeng", "Mmabatho", "Zeerust", "Groot Marico", "Bakerville"],
    "Zeerust": ["Slurry", "Groot Marico"],
    "Groot Marico": ["Slurry", "Zeerust"],
    "Bakerville": ["Mahikeng", "Slurry", "Lichtenburg"],
    "Lichtenburg": ["Bakerville", "Coligny", "Sannieshof"],
    "Coligny": ["Lichtenburg", "Ottosdal"],
    "Ottosdal": ["Coligny", "Sannieshof"],
    "Sannieshof": ["Ottosdal", "Delareyville", "Madibogo", "Lichtenburg"],
    "Delareyville": ["Sannieshof"],
    "Madibogo": ["Disaneng", "Mahikeng", "Sannieshof"]
}

# 2. Road Distances
weights = {
    ("Disaneng", "Mahikeng"): 25, ("Disaneng", "Madibogo"): 35,
    ("Mahikeng", "Mmabatho"): 10, ("Mahikeng", "Slurry"): 20,
    ("Mahikeng", "Bakerville"): 35, ("Mahikeng", "Madibogo"): 30,
    ("Mmabatho", "Slurry"): 15, ("Slurry", "Zeerust"): 35,
    ("Slurry", "Groot Marico"): 40, ("Slurry", "Bakerville"): 25,
    ("Zeerust", "Groot Marico"): 20, ("Bakerville", "Lichtenburg"): 20,
    ("Lichtenburg", "Coligny"): 30, ("Coligny", "Ottosdal"): 35,
    ("Ottosdal", "Sannieshof"): 25, ("Sannieshof", "Delareyville"): 30,
    ("Madibogo", "Sannieshof"): 35, ("Lichtenburg", "Sannieshof"): 45
}

# 3. Traffic Heuristics
heuristic = {
    "Disaneng": 70, "Mahikeng": 50, "Mmabatho": 55, "Slurry": 45,
    "Zeerust": 65, "Groot Marico": 75, "Bakerville": 30, "Lichtenburg": 20,
    "Coligny": 0, "Ottosdal": 25, "Sannieshof": 40, "Delareyville": 55, "Madibogo": 60
}

def get_cost(a, b, weights):
    if (a, b) in weights: return weights[(a, b)]
    if (b, a) in weights: return weights[(b, a)]
    return 0

def astar(graph, weights, heuristic, start, goal):
    open_set = [(heuristic[start], start)]
    came_from = {}
    g_score = {node: float("inf") for node in graph}
    g_score[start] = 0
    visit_order = []

    while open_set:
        _, current = heapq.heappop(open_set)
        if current not in visit_order: visit_order.append(current)
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1], visit_order, g_score[goal]

        for neighbor in graph[current]:
            tg = g_score[current] + get_cost(current, neighbor, weights)
            if tg < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tg
                heapq.heappush(open_set, (tg + heuristic[neighbor], neighbor))
    return None, visit_order, 0

# 4. Run
start, goal = "Disaneng", "Coligny"
path, visit_order, total_cost = astar(graph, weights, heuristic, start, goal)

print("Path:", path)
print("Cost:", total_cost)