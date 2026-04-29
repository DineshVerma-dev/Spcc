# TITLE: Design and Implement Intermediate Code generation
# AIM: Write a program to implement Three address code generation in Python/Java
# Theory:
# Code generation is one of the least formalized subjects in compiler construction. The task of the code generation
# phase of a compiler is, to take as input a given internal form representation of the source program &amp; to produce
# as output an equivalent sequence of instructions in the language of the object machine. Purpose of this phase is
# to produce the appropriate code either in assembly or machine language. This phase has parse tree as input, it uses
# code productions or rules. These productions define the operators we encounter in the parse trees. This phase tries
# to transform intermediate code into a form from which more efficient target code can be produced. Source
# Program Front end Analysis activities IC Code Optimization IC Code generator Target program Symbol table
# Literal table &amp; Other tables
# Intermediate code can translate the source program into the machine program. Intermediate code is generated
# because the compiler can’t generate machine code directly in one pass. Therefore, first, it converts the source
# program into intermediate code, which performs efficient generation of machine code further. The intermediate
# code can be represented in the form of postfix notation, syntax tree, directed acyclic graph, three address codes,
# Quadruples, and triples.
### Algorithm:
# 1. Start.
# 2. Open source file containing optimized source code in the form of three address code, in read mode.
# 3. Store the instruction set in assembly language for each corresponding instruction in three address code
# operation.
# 4. Read the input file line by line.
# 5. Replace each line of three address code instruction by corresponding set of assembly language instruction
# set.
# 6. Repeat the steps (4) &amp; (5) until the end of file.
# 7. Stop.


temp = 1

def new_temp():
    global temp
    t = "t" + str(temp)
    temp += 1
    return t

def generate_tac(expr):
    print("Original Expression:", expr)
    print("-" * 30)

    left, right = expr.split("=")
    tokens = right.strip().split()

    # Handle * and /
    i = 0
    while i < len(tokens):
        if tokens[i] in ["*", "/"]:
            t = new_temp()
            print(f"{t} = {tokens[i-1]} {tokens[i]} {tokens[i+1]}")
            tokens[i-1:i+2] = [t]
            i = 0
        else:
            i += 1

    # Handle + and -
    i = 0
    while i < len(tokens):
        if tokens[i] in ["+", "-"]:
            t = new_temp()
            print(f"{t} = {tokens[i-1]} {tokens[i]} {tokens[i+1]}")
            tokens[i-1:i+2] = [t]
            i = 0
        else:
            i += 1

    print(left.strip(), "=", tokens[0])
    print("-" * 30)


# Test expressions
generate_tac("x = a + b * c - d / e")
generate_tac("x = a + b")
generate_tac("x = a + b / r + 7")