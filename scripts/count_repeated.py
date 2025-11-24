#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  5 11:19:47 2024

@author: richardshipman
"""

# Given a sequence, count how many times there is
# repetition of the same base at two consecutive
# positions.
# Input: AACGTTCAA
# Output: 3

# Given a sequence, count how many times there is
# seq
seq = "AACGTTCAA"

# position and output iterators
pos_a = 0
pos_b = 1
output = 0

# for while if loop
# repetition of the same base at two consecutive positions.
for base in seq:
    while pos_b < len(seq):
        if seq[pos_a] == seq[pos_b]:
            output = output + 1
        pos_a = pos_a + 1
        pos_b = pos_b + 1

# print output
print(f"Input: {seq}")    
print(f"Output: {output}")
