# Richard Shipman

# Write a code that, given a string with residues, generates a list (and
# prints it) with all possible dipeptides that can be constructed
# combining the residues in the string. Repetition is possible.

# input residues
seq = 'AYS'

# for loop to gather residues for residueA
for residueA in seq:
    # for loop to gather residues for residueB
    for residueB in seq:
        # create dipeptide by adding strings A+B
        dipeptide = residueA+residueB
        # print created dipeptide string
        print(dipeptide)
    