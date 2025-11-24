#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov 24 09:43:57 2024

@author: richardshipman
"""

# kmers
# Description

# Write a function that returns a list with all the 
# words of lenght k contained in the query.

# Tests

# >>> kmers("QLNFQLMSAGQLQ", 3)
#     ['QLN', 'LNF', 'NFQ', 'FQL', 'QLM', 'LMS', 'MSA', 'SAG', 'AGQ', 'GQL', 'QLQ']
#     >>> kmers("QLNFQLMSAGQLQ", 4)
#     ['QLNF', 'LNFQ', 'NFQL', 'FQLM', 'QLMS', 'LMSA', 'MSAG', 'SAGQ', 'AGQL', 'GQLQ']
    
# Write a function that returns a list with all the 
# words of lenght k contained in the query.
def kmers(sequence,length):
    '''
    kmers funct to generate a list of kmers of defined
    length from an input sequence
    '''
    
    # kmers list accumulator
    kmers_list = list()
    
    # find seq length
    seq_length = len(sequence)
    
    # iterators
    start = 0
    stop = length
    
    # while loop to gather kmers
    while stop <= seq_length:
        kmers_list.append(sequence[start:stop])
        start += 1
        stop += 1
        
    # return kmer_list    
    return(kmers_list)

# tests
print(kmers("QLNFQLMSAGQLQ", 3))
print(kmers("QLNFQLMSAGQLQ", 4))
