
import os
import pandas as pd
import Gene_analysis


def load_files():

    folder = 'Data'
    rows = []

    for filename in os.listdir(folder):

        if filename.endswith(".txt"):

            with open(os.path.join(folder, filename), 'r') as f:
                data = f.read()

            result = output_results(data, filename)
            rows.append(result)

    df = pd.DataFrame(rows)

    # Create a result folder if it doesn't already exist
    os.makedirs("result", exist_ok=True)

    # Save the results inside the result folder
    df.to_csv(os.path.join("result", "results.csv"), index=False) # index false prevents Pandas from adding an unnecessary extra column containing row numbers to your CSV file.
    

    print(df)


def output_results(genome, filename):
    ''' This def uses all the previous functions to generate the needed data and record it in a csv file with the help of pandas library.'''

    exon_num, intron_num, exons, introns = Gene_analysis.find_exon_intron(genome)

    clean_gene = Gene_analysis.clean_genome(genome)
    gene_counts = Gene_analysis.count_nuc(clean_gene)

    # Extract the scientific name from the filename

    species_names = {
    "Canis familiaris": "Domestic dog",
    "Homo sapiens": "Human",
    "Mus musculus": "House mouse",
    "Vicugna pacos": "Alpaca",
    "Caenorhabditis elegans": "Roundworm",
    "Pan paniscus": "Bonobo"
    }

    species = filename.replace("_CYC.txt", "").replace("_", " ")
    common_name = species_names.get(species, species)

    row = {
        "Species": species,
        "Length": gene_counts["length"],
        "A": gene_counts["A"],
        "C": gene_counts["C"],
        "G": gene_counts["G"],
        "T": gene_counts["T"],
        "CE": exon_num,
        "Introns": intron_num,
        "AT %": Gene_analysis.AT_ratio(clean_gene),
        "CG %": Gene_analysis.CG_ratio(clean_gene)
    }

    return row


load_files()
