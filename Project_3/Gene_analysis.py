

def find_exon_intron(genome):
    """ this function finds the number of exon and intron inside the gene and stores them into count_num. cds is concidered as an exon. 
    Afterwards, it iterates in file and extracts the exons and the introns from our genome and stores them into two dictionaries."""

    exon_num = (genome.count("exon") + genome.count("cds"))
    intron_num = genome.count("intron")
    exons = {}
    introns = {}


    genome_list = genome.splitlines()
    current_key = None  # for knowing wich sequence we are checking now(keeping the id while we check the nucleotides for values of the key)
    Current_dictionary = None # for choosing which dictionary to use ? exons or introns?
    
    
    for line in genome_list:
        if "exon" in line or "cds" in line:
            Current_dictionary = exons
            current_key = line
            exons[current_key] = ""  # We make an empty string as the value of the key so later on we can change it to the sequence of this exon

            
        
        elif "intron" in line:
            Current_dictionary = introns
            current_key = line
            introns[current_key] = ""  # same as what we did with exons.

        elif line.startswith(('A', "T", "C", "G", 'N')) and Current_dictionary is not None: # this line was added because in the begining of the file we have nucleotides and the current dictionary is None and it raises an error.  # we added N to this part
            Current_dictionary[current_key] += line
                                    # to add the sequence as the key of the exon or intron we found and also add the next lines sequences to it until we find the next exon or intron.
        else:
            continue

    return exon_num, intron_num, exons, introns


def clean_genome(genome):
    """ This function is for cleaning our genome data so we remove everything except ACTG base pairs and we can count the nucleotides and the ratios correctly """
    genome_list = genome.splitlines()
    clean_list = []
    for line in genome_list:
        if line.startswith(("A", "T", "C", "G", 'N')): # we added N to this part
            clean_list.append(line)
            
        else:
            continue
    return "".join(clean_list).upper()


def count_nuc(genome):
    """ This def is used for counting the number of each ATCG in the given sequence."""
    Length = len(genome)
    Number_of_G = genome.count('G')
    Number_of_C = genome.count('C')
    Number_of_A = genome.count('A')
    Number_of_T = genome.count('T')
    Number_of_N = genome.count('N')                     # we added N to this part
    count_dic = {'A':Number_of_A, 'T':Number_of_T, 'C':Number_of_C, 'G':Number_of_G, 'N':Number_of_N, 'length': Length}  # I added the number of N's as the result of this function.
    return count_dic




def AT_ratio(genome):
    """ This function calculates the AT ratio of the given sequence"""
    counts = count_nuc(genome)
    ratio = (counts['A'] + counts['T']) / (counts['length'] - counts['N']) *100  # I subtracted the number of N's from the total length so the AT Ratio can be correct.
    return round(ratio, 2)


def CG_ratio(genome):
    """ This function calculates the CG ratio of the given sequence"""
    counts = count_nuc(genome)
    ratio = (counts['C'] + counts['G']) / (counts['length']  - counts['N']) * 100 # I subtracted the number of N's from the total length so the GC Ratio can be correct.
    return round(ratio, 2)



def N_ratio(genome):
    """ This function calculates the N ratio of the given sequence"""
    counts = count_nuc(genome)
    ratio = counts['N'] / counts['length'] * 100
    return round(ratio, 2)



def len_intron_exon(seq_dict):
    '''This function gets a dictionaries of sequences and 
    calculates the length for each sequence.
    Used for Exom and Intron dictionaries.'''
    result = {}
    for key, value in seq_dict.items():
        result[key] = ""
    
        result[key] = count_nuc(value)
    return result

        # Example output:
        # {
        #     "exon 1": {"A": 1, "T": 2, "C": 1, "G": 2, "length": 6},
        #     "exon 2": {"A": 2, "T": 2, "C": 1, "G": 1, "length": 6}
        # }



