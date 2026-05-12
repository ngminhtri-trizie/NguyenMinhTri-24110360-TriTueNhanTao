import random
room = [[random.randint(0,1) for _ in range(4)] for _ in range(4)]


def print_room():
    for row in room:
        print(row)
    print()


def P_moves(x, y):
    moves = []
    if x < 3:moves.append('D')   
    if x > 0:moves.append('U')   
    if y < 3:moves.append('R')    
    if y > 0:moves.append('L')   

    return moves


def reflex_agent():
    x, y = 0, 0  
    for step in range(16):

        print(f"Agent ở ({x},{y})")

        if room[x][y] == 1:
            print("=> Ô bẩn -> HÚT BỤI")
            room[x][y] = 0
        else:
            print("=> Ô sạch")

        print_room()

        moves = P_moves(x, y)
        move = random.choice(moves)

        print("Di chuyển:", move)
        print("----------------")

        if move == 'D': x += 1
        elif move == 'U': x -= 1
        elif move == 'R': y += 1
        elif move == 'L': y -= 1
print("TRẠNG THÁI BAN ĐẦU")
print_room()

reflex_agent()