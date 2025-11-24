#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  5 11:18:13 2024

@author: richardshipman
"""

# count_matches
# Description

# Given two sequences seq1 and seq2, 
# count the number of positions in which seq1 and seq2 
# contain the same residue (as if it was a sequence alignment). 
# Display both sequences with an additional line containing * 
# when there is a match. Assume seq1 and seq2 have the same length.

# Examples

# Ex1:
# With sequences defined as the following variables:
# seq1 = "AAAAAAAA"
# seq2 = "AGCTATAA"

# The output should be:
# AAAAAAAA
# AGCTATAA
# *   * ** 
# found 4 matches as indicated by *

# Ex2: 
# With sequences defined as the following variables:
# seq1 = "AAAAAAAA"
# seq2 = "TTTTTTTT"

# The output should be:
# AAAAAAAA
# TTTTTTTT
# found 0 matches as indicated by *

# Given two sequences seq1 and seq2, ...
# Assume seq1 and seq2 have the same length.
#define seq1 seq2 str
seq1 = 'AAAAAAAA'
seq2 = 'AGCTATAA'

# count the number of positions in which seq1 and seq2 
# contain the same residue (as if it was a sequence alignment). 
seq1_list = list()
seq2_list = list()

# convert seq1 str to list
for base in seq1:
    seq1_list.append(base)

# convert seq2 str to list
for base in seq2:
    seq2_list.append(base)

# match str for * seq
matches = ""

# if loop on zipped list, check for and record matches
if len(seq1_list) == len(seq2_list):
    for x, y in zip(seq1_list, seq2_list):
        if x == y:
            matches = matches + "*"
        else:
            matches = matches + " "

# calc match count total
matches_count = matches.count("*")

# Display both sequences with an additional line containing * 
# when there is a match. 
print(seq1)
print(seq2)
print(matches)
print(f"found {matches_count} matches as indicated by *")
