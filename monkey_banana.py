import heapq

# State = (monkey_pos, box_pos, on_box, has_banana)

start_state = ("door", "window", False, False)
goal_state = True


# Heuristic function
def heuristic(state):
    monkey_pos, box_pos, on_box, has_banana = state

    if has_banana:
        return 0

    if monkey_pos != "middle":
        return 2

    if box_pos != "middle":
        return 1

    if not on_box:
        return 1

    return 0


# Generate neighbors
def get_neighbors(state):
    monkey_pos, box_pos, on_box, has_banana = state
    neighbors = []

    # move monkey to middle
    if monkey_pos != "middle":
        neighbors.append(("middle", box_pos, False, False))

    # push box to middle
    if monkey_pos == box_pos and box_pos != "middle":
        neighbors.append(("middle", "middle", False, False))

    # climb box
    if monkey_pos == box_pos and not on_box:
        neighbors.append((monkey_pos, box_pos, True, False))

    # grab banana
    if monkey_pos == "middle" and box_pos == "middle" and on_box:
        neighbors.append((monkey_pos, box_pos, True, True))

    return neighbors


# A* Algorithm
def astar(start):

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    cost_so_far = {}

    came_from[start] = None
    cost_so_far[start] = 0

    while open_list:

        _, current = heapq.heappop(open_list)

        if current[3] == goal_state:
            break

        for next_state in get_neighbors(current):

            new_cost = cost_so_far[current] + 1

            if next_state not in cost_so_far or new_cost < cost_so_far[next_state]:

                cost_so_far[next_state] = new_cost
                priority = new_cost + heuristic(next_state)

                heapq.heappush(open_list, (priority, next_state))
                came_from[next_state] = current

    return came_from, current


# Print solution
def print_solution(came_from, goal):

    path = []

    while goal is not None:
        path.append(goal)
        goal = came_from[goal]

    path.reverse()

    print("\nSolution Steps:\n")

    for step in path:
        print(step)


# Run program
came_from, goal = astar(start_state)

print_solution(came_from, goal)