#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 11 11:59:21 2024

@author: richardshipman
"""

# Complementary
# Description

# Create a module with the functions compl(seq), 
# reverse(seq) and rev_compl(seq) that return the 
# complementary sequence, the reverse and the reverse 
# complementary respectively.

# that given a DNA sequence prints the complementary, the reverse and the
# reverse complementary sequences
# HINT: try seq[::-1] or list(reversed(seq))

# Tests

#     >>> compl('AACTAAG')
#     'TTGATTC'

#     >>> reverse('AACTAAG')
#     'GAATCAA'

#     >>> rev_compl('AACTAAG')
#     'CTTAGTT'

# Create a module with the functions compl(seq), 
# reverse(seq) and rev_compl(seq) that return the 
# complementary sequence, the reverse and the reverse 
# complementary respectively.

# complementary sequence function
def compl(seq):
    '''return the complementary sequence'''
    compl_seq = ''
    for base in seq:
        if base == 'A':
            compl_seq = compl_seq + 'T'
        elif base == 'T':
            compl_seq = compl_seq + 'A'
        elif base == 'C':
            compl_seq = compl_seq + 'G'
        elif base == 'G':
            compl_seq = compl_seq + 'C'
        else:
            print('Unknown base.')
    return(compl_seq)

# reverse sequence sequence function 
def reverse(seq):
    '''return the reverse sequence'''
    #backwards / reverse splitting by -1
    rev_seq = seq[::-1]
    return(rev_seq)

# reverse compl sequence function 
def rev_compl(seq):
    '''return the reverse complementary sequence'''
    rev_compl_seq = reverse(compl(seq))
    return(rev_compl_seq)

# def seq str
seq = 'AACTAAG'

# test compl function
compl_test = compl(seq)
print(compl_test)

# test reverse function
reverse_test = reverse(seq)
print(reverse_test)

# test rev_compl function
rev_compl_test = rev_compl(seq)
print(rev_compl_test)
