import os
import Gene_analysis

def load_files():

    folder = 'Data'

    for filename in os.listdir(folder):
        with open(os.path.join(folder, filename), 'r') as f:
            data = f.read()
            print(filename)




def output_results():
    ''' This def uses all the previous functions to generate the needed data and record it in a csv file with the help of pandas library.'''

    exon_num, intron_num, exons, introns = find_exon_intron(genome)

    rows = []

    clean_gene = clean_genome(genome)
    gene_counts = count_nuc(clean_gene)

    rows.append({
        "ID": "Gene",
        "Type": "Gene",
        "Length": gene_counts["length"],
        "A": gene_counts["A"],
        "C": gene_counts["C"],
        "G": gene_counts["G"],
        "T": gene_counts["T"],
        "Number of exons": exon_num,
        "Number of introns": intron_num, 
        "AT_ratio": AT_ratio(clean_gene)
    })

    exon_counts = len_intron_exon(exons)

    for exon_id, counts in exon_counts.items():
        rows.append({
            "ID": exon_id,
            "Type": "Exon",
            "Length": counts["length"],
            "A": counts["A"],
            "C": counts["C"],
            "G": counts["G"],
            "T": counts["T"],
            "AT_ratio": AT_ratio(exons[exon_id])
        })

    intron_counts = len_intron_exon(introns)

    for intron_id, counts in intron_counts.items():
        rows.append({
            "ID": intron_id,
            "Type": "Intron",
            "Length": counts["length"],
            "A": counts["A"],
            "C": counts["C"],
            "G": counts["G"],
            "T": counts["T"],
            "AT_ratio": AT_ratio(introns[intron_id])
        })

    df = pd.DataFrame(rows)

    df.to_csv("results.csv", index=False)
    df.to_string("results.txt", index=False)


output_results()