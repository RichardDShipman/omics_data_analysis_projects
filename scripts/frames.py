#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 12 22:35:48 2024

@author: richardshipman
"""

# frames
# Description

# Define a functoin reading_frames() which takes as 
# arguments a position (0, 1 or 2) and a DNA/RNA (str) 
# and returns a list with the triplets that would be 
# translated into protein. Ex: GTGATTAA could be grouped 
# in 0) GTG ATT AA, 1) G TGA TTA A or 2) GT GAT TAA

# Tests

#     >>> reading_frames(0, 'GTGATTAA')
#     ['GTG', 'ATT']
#     >>> reading_frames(1, 'GTGATTAA')
#     ['TGA', 'TTA']
#     >>> reading_frames(2, 'GTGATTAA')
#     ['GAT', 'TAA']

# Define a functoin reading_frames()   
def reading_frames(pos,seq):
    '''read frames funct. to return triples list from  seq'''
    '''from a given position '''
    
    # triples list to store results
    triplets = list()
    
    # define seq length and start and end iterators
    length = len(seq)
    start = pos
    end = pos + 3
    
    # while loop to grab triplet and then move onto next frame
    while start <= length and end <= length:
        triplets.append(seq[start:end])
        start = start + 3
        end = end + 3

    # print return the triples lists
    return(print(triplets))

# define seq str
seq = "GTGATTAA"

# test reading_frames function with pos 0, 1, 2
reading_frames(0, seq)
reading_frames(1, seq)
reading_frames(2, seq)



