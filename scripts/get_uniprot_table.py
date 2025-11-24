#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 25 13:50:45 2024

@author: richardshipman
"""

# get_uniprot_table
# Description

# Write a function uniprotquery2pandas(query) that sends a query to the UniProt site and returns the data in a panda's DataFrame. As an example of a query, the url for the query "muscarinic+receptor" is this one.
# Hint

# df = pd.DataFrame(data=data_in_rows, columns=column_names)

# where data_in_rows is a list of list (with the actual data) and column_names a list with just the attribute names
# Tests

#     >>> df = uniprotquery2pandas("muscarinic+receptor")
#     >>> df.columns[1]
#     'Entry Name'
#     >>> len(df) > 10
#     True
#     >>> df.loc['O00622']['Entry Name']
#     'CCN1_HUMAN'
