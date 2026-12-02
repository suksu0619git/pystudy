from collections import deque
grid = []

for i in range(5):
    line = input().strip()
    grid.append(list(line))

gridStar = []

for row in range(5):
    for col in range(5):
        if grid[row][col] == "*":
            gridStar.append((row, col))
direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]

start = tuple(gridStar)
queue = deque([(start, 0)])
visited = {start}

while queue:
    stars, count = queue.popleft()
    check = deque([stars[0]])
    connected = {stars[0]}

    while check:
        row, col = check.popleft()

        for dr, dc in direction:
            nextPos = (row + dr, col + dc)

            if nextPos in stars and nextPos not in connected:
                connected.add(nextPos)
                check.append(nextPos)
    if len(connected) == len(stars):
        print(count)
        break
    for i in range(len(stars)):
        row, col = stars[i]

        for dr, dc in direction:
            nr = row + dr
            nc = col + dc
            if not (0 <= nr < 5 and 0 <= nc < 5):
                continue

            if (nr, nc) in stars:
                continue

            newStars = list(stars)
            newStars[i] = (nr, nc)
            newStars.sort()
            nextState = tuple(newStars)

            if nextState not in visited:
                visited.add(nextState)
                queue.append((nextState, count + 1))