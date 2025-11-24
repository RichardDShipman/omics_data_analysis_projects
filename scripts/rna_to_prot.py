#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 12 22:36:26 2024

@author: richardshipman
"""

# rna_to_prot
# Description

# Write a script that reads RNA sequences and translates 
# them to protein alphabet (you can finde the standard 
# genetic code here). You will need two functions: 1) 
# read_gencode(xxx): should read the file and return 
# a dictionary with the genetic code. 2) 
# rna2prot(xxx): should take list of triplets and 
# return a string with the protein sequence.

# Tests

#     >>> len(read_gencode("gencode.txt"))
#     64
#     >>> rna2prot(["AUU", "CAU", "AUC"])
#     'IHI'
#     >>> rna2prot(["ATT", "CAT", "ATC"])
#     'IHI'
#     >>> rna2prot(["CGA", "GUG", "UAA"])
#     'RV/'

# funct read_gencode(xxx): should read the file and return 
# a dictionary with the genetic code.
def read_gencode(file_name):
    '''read gencode file function'''
    '''inputs file with gencode codon table'''
    '''outputs gencode dictionary with codons to amino acids'''
    
    # create gencode_dict
    gencode_dict = {}
    
    # for loop for each line
    for line in open(file_name):
        # split line into list
        codon = line.split(' ')
        # add codon info to gencode_dict
        gencode_dict[codon[0]] = codon[1].replace('\n', '')
        
    # return gencode dict
    return(gencode_dict)

# funct rna2prot(xxx): should take list of triplets and 
# return a string with the protein sequence.
def rna2prot(triplets):
    '''rna2prot funct'''
    '''inputs triplets list and returns aa_seq str '''
    '''according to gencode codon table.'''
    
    # gencode_dic
    gencode_dict = read_gencode("gencode.txt")
    
    # amino acid string iterator aa_seq
    aa_seq = ''
    
    # for loop for triples to triples
    for triplet in triplets:
        # append aa_seq str with triple code
        aa_seq = aa_seq + gencode_dict[triplet]
    
    # return aa_seq of characters
    return(aa_seq)

# tests
print(len(read_gencode("gencode.txt")))
print(rna2prot(["AUU", "CAU", "AUC"]))
print(rna2prot(["CGA", "GUG", "UAA"]))
