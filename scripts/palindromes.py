#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 11 12:00:15 2024

@author: richardshipman
"""

# Palindromes
# Description

# Implement the three algorithms to detect palindromes described in 
# class as 3 functions palin1(), palin2() and palin3() in a module. 
# They should all take a sequence (str) and return a boolean. 
# Be sure that the three algorithms work with sequences with 
# even and odd number of elements.

# Algorithm 1
# ● From ACCTAGGT build the complementary TGGATCCA
# ● Reverse this complementary sequence:
# TGGATCCA → ACCTAGGT
# 01234567 → 76543210
# ● If the reversed complementary sequence is the same as the
# original → is palindromic

# Algorithm 2
# ● Divide ACCTAGGT in two halves (ACCT, AGGT)
# ● Take the second half (AGGT) and build the complementary
# sequence (TCCA).
# ● Reverse the complementary sequence of the second half:
# TCCA → ACCT
# 0123 → 3210
# ● If the first half (ACCT) is the same as the reversed 

# Algorithm 3
# ▪ Take the first and the last base of ACCTAGGT (A s[0], T s[-1])
# ▪ Transform the last base (T s[-1]) to the complementary pair (A).
# ▪ Compare the first base (A s[0]) and the complementary of the last
# (A).
# ▪ If they are not equal, the sequence cannot be palindromic (no need to continue comparing)
# ▪ If they are equal: proceed repeating the same operation with indexes [1] and [-2], [2] and [-3] and so on …
# ▪ If we reach the center of the sequence → is palindromic

# Tests

#     >>> palin1('ACCTAGGT')
#     True
#     >>> palin1('GCCGAGGT')
#     False
#     >>> palin2('ACCTAGGT')
#     True
#     >>> palin2('GCCGAGGT')
#     False
#     >>> palin2('ACCAGGT')
#     False
#     >>> palin3('ACCTAGGT')
#     True
#     >>> palin3('GCCGAGGT')
#     False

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

# reverse sequence function 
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

# palin1

# Algorithm 1
# ● From ACCTAGGT build the complementary TGGATCCA
# ● Reverse this complementary sequence:
# TGGATCCA → ACCTAGGT
# 01234567 → 76543210
# ● If the reversed complementary sequence is the same as the
# original → is palindromic






