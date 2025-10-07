# vector_clock.py

class VectorClock:
    def __init__(self, node_id, nodes):
        # Initialize all node counters to 0
        self.node_id = node_id
        self.clock = {n: 0 for n in nodes}

    def increment(self):
        """Increment the local node’s clock."""
        self.clock[self.node_id] += 1

    def update(self, other_clock):
        """Merge this clock with another."""
        for node in other_clock:
            self.clock[node] = max(self.clock.get(node, 0), other_clock[node])

    def compare(self, other_clock):
        """Compare two clocks and return relation."""
        less = False
        greater = False

        for node in set(self.clock.keys()).union(other_clock.keys()):
            a = self.clock.get(node, 0)
            b = other_clock.get(node, 0)
            if a < b:
                less = True
            elif a > b:
                greater = True

        if less and not greater:
            return "happens-before (→)"
        elif greater and not less:
            return "happens-after (←)"
        elif greater and less:
            return "concurrent (‖)"
        else:
            return "equal (=)"

    def to_dict(self):
        return dict(self.clock)
