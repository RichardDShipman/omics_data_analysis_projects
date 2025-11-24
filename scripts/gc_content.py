# Richard Shipman


# Compute GC content of a DNA sequence

seq = "ATCGATCGATCG" 
num_g = seq.count("G")
num_c = seq.count("C")
length = len(seq)
gc_content = (num_g + num_c) / length * 100
print(gc_content)