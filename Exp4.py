# Implementation of Top Down Parser
# AIM: Write a Program to implement Recursive Decent Parser in Python/Java.
# Theory:
# A parse tree is an entity which represents the structure of the derivation of a terminal string
# from some non-terminal (not necessarily the start symbol).
# The definition is as in the book. Key features to define are the root ∈ V and yield ∈ Σ* of
# each tree.
# For each σ ∈ Σ, there is a tree with root σ and no children; its yield is σ
# For each rule A → ε, there is a tree with root A and one child ε; its yield is ε If
# t1, t2, ..., tn are parse trees with roots r1, r2, ..., rn and respective
# yields y1, y2, ..., yn, and A → r1r2...rn is a production, then there is a parse tree with
# root A whose children are t1, t2, ..., tn. Its root is A and its yield is y1y2...yn
# Observe that parse trees are constructed from bottom up, not top down. The actual
# construction of &quot;adding children&quot; should be made more precise, but we intuitively know
# what&#39;s going on.
# The way the production rules are implemented (derivation) divides parsing into two types :
# top-down parsing and bottom-up parsing.
### LL Parsing Algorithm
# We may stick to deterministic LL(1) for parser explanation, as the size of table grows
# exponentially with the value of k. Secondly, if a given grammar is not LL(1), then usually, it is
# not LL(k), for any given k.
# Given below is an algorithm for LL(1) Parsing:
# A grammar G is LL(1) if A → α | β are two distinct productions of G:
# for no terminal, both α and β derive strings beginning with a.
# at most one of α and β can derive empty string.
# if β → t, then α does not derive any string beginning with a terminal in FOLLOW(A).




# Given Grammar


print("Given Grammar:\n")
print("A  -> B A'")
print("A' -> + B A' | ε")
print("B  -> C B'")
print("B' -> * C B' | ε")
print("C  -> i")

# FIRST sets
FIRST = {
    "A": {"i"},
    "A'": {"+", "ε"},
    "B": {"i"},
    "B'": {"*", "ε"},
    "C": {"i"}
}

print("\nFIRST Sets")
for k, v in FIRST.items():
    print(f"FIRST({k}) = {v}")

# FOLLOW sets
FOLLOW = {
    "A": {"$"},
    "A'": {"$"},
    "B": {"+", "$"},
    "B'": {"+", "$"},
    "C": {"*", "+", "$"}
}

print("\nFOLLOW Sets")
for k, v in FOLLOW.items():
    print(f"FOLLOW({k}) = {v}")

# Predictive parsing table
table = {
    ("A", "i"): "B A'",
    ("A'", "+"): "+ B A'",
    ("A'", "$"): "ε",
    ("B", "i"): "C B'",
    ("B'", "*"): "* C B'",
    ("B'", "+"): "ε",
    ("B'", "$"): "ε",
    ("C", "i"): "i"
}

terminals = ["i", "+", "*", "$"]
nonterminals = ["A", "A'", "B", "B'", "C"]

# Print Predictive Parsing Table
print("\nPredictive Parsing Table\n")
print(f"{'NT':<6}{'i':<15}{'+':<15}{'*':<15}{'$':<15}")
print("-" * 66)

for nt in nonterminals:
    i_rule = table.get((nt, "i"), "")
    p_rule = table.get((nt, "+"), "")
    s_rule = table.get((nt, "*"), "")
    d_rule = table.get((nt, "$"), "")

    if i_rule:
        i_rule = nt + " -> " + i_rule
    if p_rule:
        p_rule = nt + " -> " + p_rule
    if s_rule:
        s_rule = nt + " -> " + s_rule
    if d_rule:
        d_rule = nt + " -> " + d_rule

    print(f"{nt:<6}{i_rule:<15}{p_rule:<15}{s_rule:<15}{d_rule:<15}")

# Stack Parsing
print("\nStack Parsing\n")

inp = input("Enter string: ") + "$"
stack = ["$", "A"]
i = 0

print(f"\n{'Stack':<15}{'Input':<15}{'Action'}")
print("-" * 40)

while True:
    stack_str = "".join(stack)
    input_str = inp[i:]
    top = stack[-1]
    current = inp[i]

    if top == current == "$":
        print(f"{stack_str:<15}{input_str:<15}ACCEPT")
        break

    elif top == current:
        print(f"{stack_str:<15}{input_str:<15}Match {current}")
        stack.pop()
        i += 1

    elif top in nonterminals:
        rule = table.get((top, current))

        if rule is None:
            print("ERROR: String Rejected")
            break

        print(f"{stack_str:<15}{input_str:<15}{top} -> {rule}")
        stack.pop()

        if rule != "ε":
            symbols = rule.split()[::-1]
            for s in symbols:
                stack.append(s)

    else:
        print("ERROR")
        break