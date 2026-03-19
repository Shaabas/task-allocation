import itertools

# Robots and capacities
robots = ["R1", "R2", "R3", "R4"]
robot_capacity = {
    "R1": 3,
    "R2": 3,
    "R3": 3,
    "R4": 3
}

# Tasks
tasks = ["T1", "T2", "T3", "T4"]

# Cost matrix (Robot x Task)
cost_matrix = [
    [9, 2, 7, 8],
    [6, 4, 3, 7],
    [5, 8, 1, 8],
    [7, 6, 9, 4]
]

output = []

# Robots
output.append("ROBOT LIST AND CAPACITIES\n")
for r in robots:
    output.append(f"{r} -> Capacity: {robot_capacity[r]}")

# Tasks
output.append("\nTASK LIST")
for t in tasks:
    output.append(t)

# Cost Matrix
output.append("\nCOST/TIME MATRIX (Robot x Task)\n")
header = "   " + " ".join(tasks)
output.append(header)

for i in range(len(robots)):
    row = robots[i] + "  " + " ".join(str(x) for x in cost_matrix[i])
    output.append(row)

# Allocation logic
output.append("\nPOSSIBLE ALLOCATIONS CONSIDERED\n")

n = len(robots)
perms = list(itertools.permutations(range(n)))

best_cost = float('inf')
best_assignment = None

for perm in perms:
    total_cost = 0
    allocation = []

    for i in range(n):
        cost = cost_matrix[i][perm[i]]
        total_cost += cost
        allocation.append(f"{robots[i]}->{tasks[perm[i]]}({cost})")

    output.append(" | ".join(allocation) + f"  Total = {total_cost}")

    if total_cost < best_cost:
        best_cost = total_cost
        best_assignment = perm

# Final result
output.append("\nFINAL OPTIMAL TASK ALLOCATION\n")

for i in range(n):
    output.append(
        f"{robots[i]} assigned to {tasks[best_assignment[i]]} Cost = {cost_matrix[i][best_assignment[i]]}"
    )

output.append(f"\nTOTAL MINIMUM COST = {best_cost}")
output.append("\nALGORITHM: Brute Force Assignment")
output.append("TIME COMPLEXITY: O(n!)")

# Save to file
file_name = "robot_task_allocation_output.txt"

with open(file_name, "w") as f:
    for line in output:
        f.write(line + "\n")

print(f"Saved to {file_name}")
