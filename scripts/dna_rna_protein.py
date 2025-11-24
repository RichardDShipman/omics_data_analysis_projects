#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  5 19:19:14 2024

@author: richardshipman
"""

# dna_rna_protein.py

# Detect DNA, RNA or protein

# Think of a possible algorithm to detect the type of sequence that
# the user enters (expect only DNA, RNA or protein). Write it!
# The code should show a message with the text "DNA" or "RNA",
# or "Protein", accordingly.
# ▪ ACTGTGTAA 🡨 DNA
# ▪ ACUGCUAG 🡨 RNA
# ▪ AHPLCTGA 🡨 protein
# To request input to the user, use the input() function with something like
# sequence = input(‘Write your sequence: ‘)

# bio seqs
dna_seq = 'ACTGTGTAA'
rna_seq = 'ACUGCUAG'
protein_seq = 'AHPLCTGA'

# amino 3 to 1 dict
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

# Think of a possible algorithm to detect the type of sequence that
# the user enters (expect only DNA, RNA or protein). Write it!

# input to test
seq_list = list((dna_seq, rna_seq, protein_seq))

# output
output = list()

# for seq in seq_list:
#     if seq in ['U']:
#         output.append('RNA')
#     elif seq in ['R', 'D', 'P', 'H', 'S']:
#         output.append('Protein')
    
# print(output)


for seq in seq_list:
    for monomer in seq:
        # RNA test
        if monomer == 'U':
            output.append('RNA')
        elif monomer == 'R' or monomer == 'H':
            output.append('Protein')
        else:
            output.append('DNA')

print(output)

# for seq in seq_list:
#     if seq.find('U') > 0:
#         output.append('RNA')
#     elif seq.find(['R', 'D', 'P', 'H', 'D']):
#         output.append('Protein')

# print(output)
    