# Experiment No. 7
# TITLE: Implementation of code generation phase of compiler.
# AIM: Write a program to implement code generation for the given grammar in Python /Java
# Theory:
# What is Code Generation?
# The first part of a compiler analyzes the source code into a structure that carries the meaning of the program; this
# structure is generally the abstract syntax tree that’s been checked and decorated. (Remember decorated means all
# identifier references have been resolved.)
# From this structure we can generate the corresponding code in some other language, the target language. This is
# what a code generator does.
# Register and Address Descriptors:
# A register descriptor contains the track of what is currently in each register. The register descriptors show that all
# the registers are initially empty.
# An address descriptor is used to store the location where current value of the name can be found at run time.

##### A code-generation algorithm: #####

# The algorithm takes a sequence of three-address statements as input. For each three address statement of the form
# a:= b op c perform the various actions. These are as follows:
# 1. Invoke a function getreg to find out the location L where the result of computation b op c should be stored.
# 2. Consult the address description for y to determine y&#39;. If the value of y currently in memory and register
# both then prefer the register y&#39; . If the value of y is not already in L then generate the instruction MOV y&#39;
# , L to place a copy of y in L.
# 3. Generate the instruction OP z&#39; , L where z&#39; is used to show the current location of z. if z is in both then
# prefer a register to a memory location. Update the address descriptor of x to indicate that x is in location
# L. If x is in L then update its descriptor and remove x from all other descriptor.
# 4. If the current value of y or z have no next uses or not live on exit from the block or in register then alter
# the register descriptor to indicate that after execution of x : = y op z those register will no longer contain
# y or z.

n = int(input("Enter number of statements: "))

for i in range(n):
    s = input("Enter statement: ")
    left, right = s.split("=")

    # Remove spaces
    left = left.strip()
    right = right.strip()

    if "+" in right:
        a, b = right.split("+")
        op = "ADD"
    elif "-" in right:
        a, b = right.split("-")
        op = "SUB"
    elif "*" in right:
        a, b = right.split("*")
        op = "MUL"
    elif "/" in right:
        a, b = right.split("/")
        op = "DIV"
    else:
        print("MOV R0,", right)
        print("MOV", left + ", R0\n")
        continue

    a = a.strip()
    b = b.strip()

    print("MOV R0,", a)
    print(op, "R0,", b)
    print("MOV", left + ", R0\n")