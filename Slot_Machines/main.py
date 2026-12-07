class Machines:
    def __init__(self, reward, cycle, counts):
        self.reward = reward
        self.cycle = cycle
        self.counts = counts

    def play(self):
        self.counts += 1
        if self.counts == self.cycle:
            self.counts = 0
            return self.reward
        return 0

quarters = int(input())
machines = [
    Machines(reward=30, cycle=35, counts=int(input())),
    Machines(reward=60, cycle=100, counts=int(input())),
    Machines(reward=9, cycle=10, counts=int(input()))
]

plays = 0
turn = 0

while quarters > 0:
    quarters -= 1
    plays += 1
    quarters += machines[turn].play()
    turn = (turn + 1) % 3

print(f"Martha plays {plays} times before going broke.")
