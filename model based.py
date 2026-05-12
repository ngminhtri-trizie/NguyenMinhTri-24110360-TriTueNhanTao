import random
SIZE = 4
room = [[random.randint(0,1) for _ in range(SIZE)] for _ in range(SIZE)]
visited = [[False for _ in range(SIZE)] for _ in range(SIZE)]
def print_room():
    for row in room:
        print(row)
    print()
def P_moves(x, y):
    moves = []
    if x < SIZE-1:moves.append('D')
    if x > 0:moves.append('U')
    if y < SIZE-1:moves.append('R')
    if y > 0:moves.append('L')
    return moves


def move(x, y, direction):

    if direction == 'D':
        return x+1, y

    elif direction == 'U':
        return x-1, y

    elif direction == 'R':
        return x, y+1

    elif direction == 'L':
        return x, y-1
def model_based_agent():

    x, y = 0, 0

    for step in range(30):

        print(f"Agent ở ({x},{y})")

        visited[x][y] = True

        if room[x][y] == 1:
            print("=> Ô bẩn -> HÚT BỤI")
            room[x][y] = 0

        else:
            print("=> Ô sạch")

        print_room()
        clean = True

        for row in room:
            if 1 in row:
                clean = False

        if clean:
            print("PHÒNG ĐÃ SẠCH!")
            break
        possible = P_moves(x, y)

        moved = False
        for d in possible:
            nx, ny = move(x, y, d)
            if visited[nx][ny] == False:
                x, y = nx, ny
                moved = True
                break

        if moved == False:
            d = random.choice(possible)
            x, y = move(x, y, d)

        print("-------------------")
print("TRẠNG THÁI BAN ĐẦU")
print_room()

model_based_agent()