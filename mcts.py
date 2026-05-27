import random
import math


class Node:

    def __init__(self, state, parent=None):

        self.state = state
        self.parent = parent
        self.children = []
        self.visits = 0
        self.wins = 0

    def uct(self):

        if self.visits == 0:
            return math.inf

        return (
            self.wins / self.visits +
            math.sqrt(2 * math.log(self.parent.visits) / self.visits)
        )


def select(node):

    while node.children:
        node = max(node.children, key=lambda child: child.uct())

    return node


def expand(node):

    for i in range(2):

        child_state = node.state + [i]

        child = Node(child_state, node)

        node.children.append(child)


def simulate(node):

    return random.choice([0, 1])


def backpropagate(node, result):

    while node:

        node.visits += 1
        node.wins += result

        node = node.parent


def mcts(root, iterations):

    for _ in range(iterations):

        node = select(root)

        if node.visits > 0:

            expand(node)

            node = random.choice(node.children)

        result = simulate(node)

        backpropagate(node, result)

    return max(root.children, key=lambda c: c.visits)


root = Node([])

expand(root)

best_child = mcts(root, 100)

print("Best Child State:", best_child.state)
print("Visits:", best_child.visits)
print("Wins:", best_child.wins)
