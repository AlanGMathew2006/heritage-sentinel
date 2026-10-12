
from logic import forward_chain

facts = {"A"}
clauses = [
    (frozenset({"A"}), "B"),
    (frozenset({"A"}), "C"),
    (frozenset({"B"}), "C")
]

# Run once normally
known1, why1 = forward_chain(facts, clauses)

# Run again with shuffled clause order
import random
shuffled = clauses[:]
random.shuffle(shuffled)
known2, why2 = forward_chain(facts, shuffled)

print("Known1:", known1)
print("Why1:", why1)
print("Known2:", known2)
print("Why2:", why2)
