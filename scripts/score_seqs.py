#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov 24 09:43:26 2024

@author: richardshipman
"""

# score_seqs
# Description

# Write a function score_seqs(seq1, seq2, match, 
# mismatch) that computes the alignment score between 
# two sequences (seq1 and seq1) using a match and 
# a mismatch score. Both sequeces should have the same 
# lenght; otherwise the score should be 0.

# Tests

#     >>> score_seqs("THEFASTCAT", "THEFASTCAT", 1, -1)
#     10
#     >>> score_seqs("THEFASTCAT", "THELASTCAT", 1, -1)
#     8
#     >>> score_seqs("THEFASTCAT", "THELASTRAT", 1, -1)
#     6
#     >>> score_seqs("THEFASTCAT", "THE", 1, -1)
#     0

# Write a function score_seqs(seq1, seq2, match, 
# mismatch) that computes the alignment score between 
# two sequences 
def score_seqs(seq1,seq2,match,mismatch):
    '''
    function to compute the alignment score
    between two sequences with match and mismatch
    values to comput scores
    '''
    
    # set score to zero
    score = 0
    
    # create seqs lists
    seq1_list = list()
    seq2_list = list()

    # convert seq strings into lists
    for i in seq1:
        seq1_list.append(i)
    for i in seq2:
        seq2_list.append(i)
    
    # zip seq lists together
    seqs_list = zip(seq1_list, seq2_list)
    
    # compare lists in order and compute to score
    for x,y in seqs_list:
        
        # match scoring
        if x == y:
            score = score + match
        
        # mismatch scoring
        else:
            score = score + mismatch

    # if seq lengths are not equal, score equals 0
    if len(seq1) != len(seq2):
        score = 0
    
    # return score numeric
    return(score)

# tests
print(score_seqs("THEFASTCAT", "THEFASTCAT", 1, -1))
print(score_seqs("THEFASTCAT", "THELASTCAT", 1, -1))
print(score_seqs("THEFASTCAT", "THELASTRAT", 1, -1))
print(score_seqs("THEFASTCAT", "THE", 1, -1))
