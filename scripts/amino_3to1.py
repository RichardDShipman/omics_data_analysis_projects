#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  5 11:20:31 2024

@author: richardshipman
"""

# Convert a string of type Ala-Phe-Gly-Ala-Gly-Phe from
# three letter to one letter amino acid code (AFGAGF)
# using a dictionary.

# HINT: copy the list in amino.txt to your script; remember
# dict().

# three letter to one letter amino acid code dict
three2one = dict(
    [
        ["ALA", "A"],
        ["ARG", "R"],
        ["ASP", "D"],
        ["THR", "T"],
        ["PRO", "P"],
        ["HIS", "H"],
        ["SER", "S"],
        ["TRP", "W"],
        ["GLY", "G"],
        ["PHE", "F"],
        ["GLU", "E"],
        ["CYS", "C"],
        ["TYR", "Y"],
        ["VAL", "V"],
        ["LYS", "K"],
        ["GLN", "Q"],
        ["ASN", "N"],
        ["LEU", "L"],
        ["MET", "M"],
        ["ILE", "I"],
    ]
)

# input
# a string of type Ala-Phe-Gly-Ala-Gly-Phe 
aa_str = 'Ala-Phe-Gly-Ala-Gly-Phe'

# convert to upper case
aa_str = aa_str.upper()

# split input into list by '-'
three_letter_aa_list = list(aa_str.split('-'))

# one letter aa iterator
one_letter_aa_list = list()

# Convert a string  from three letter 
# to one letter amino acid code
for amino in three_letter_aa_list:
    one_letter_aa_list.append(three2one[amino])

# convert to desired str format
aa_seq = ''
for amino in one_letter_aa_list:
    aa_seq = aa_seq + amino
    
# print output aa_seq str
print(aa_seq)
