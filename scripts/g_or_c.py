# Richard Shipman

# Write a code that prints, for each character of a
# sequence, a message telling if the character contains G,
# C or another type of base.

# dna sequence
seq = 'CAGCTATCG'

# for loop for base in seq
for base in seq:
    # if statement to check if G or C then print found
    if base in 'GC':
        print("I found G or C.")
    # else statement to print A or T found
    else:
        print("I found another type of base A or T.")
    