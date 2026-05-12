import random
import time

GOAL_STATE = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

class ModelBasedReflexAgent:
    def __init__(self):
        self.state = None
        self.action = None
    def update_state(self, percept):
        self.state = percept
        return self.state
    def find_blank(self, state):
        for i in range(3):
            for j in range(3):

                if state[i][j] == 0:
                    return i, j

    def goal_test(self, state):
        return state == GOAL_STATE

    def possible_actions(self, state):
        x, y = self.find_blank(state)
        actions = []
        if x > 0:actions.append("UP")
        if x < 2:actions.append("DOWN")
        if y > 0:actions.append("LEFT")
        if y < 2:actions.append("RIGHT")
        return actions
    
    def rule_match(self, state):

        actions = self.possible_actions(state)
        rule = random.choice(actions)
        return rule

    def move(self, state, action):
        x, y = self.find_blank(state)
        new_state = [row[:] for row in state]

        if action == "UP":
            new_state[x][y], new_state[x - 1][y] = (
                new_state[x - 1][y],
                new_state[x][y]
            )

        elif action == "DOWN":
            new_state[x][y], new_state[x + 1][y] = (
                new_state[x + 1][y],
                new_state[x][y]
            )

        elif action == "LEFT":
            new_state[x][y], new_state[x][y - 1] = (
                new_state[x][y - 1],
                new_state[x][y]
            )

        elif action == "RIGHT":
            new_state[x][y], new_state[x][y + 1] = (
                new_state[x][y + 1],
                new_state[x][y]
            )
        return new_state

    def act(self, percept):
        state = self.update_state(percept)
        action = self.rule_match(state)
        self.action = action
        return action

def print_state(state):
    for row in state:
        print(row)
    print()

initial_state = [
    [1, 2, 3],
    [4, 0, 5],
    [8, 7, 6]
]

agent = ModelBasedReflexAgent()
current_state = initial_state
step = 0
print("========== START ==========\n")

while True:
    print("BƯỚC:", step)
    print("Trạng thái hiện tại:")
    print_state(current_state)


    if agent.goal_test(current_state):
        print("ĐÃ ĐẠT TRẠNG THÁI MỤC TIÊU!")
        break

    action = agent.act(current_state)
    print("Hành động được chọn:", action)
    current_state = agent.move(current_state, action)
    step += 1
    time.sleep(1)


    if step == 25:
        print("DỪNG SAU 25 BƯỚC")
        break

print("\n========== END ==========")