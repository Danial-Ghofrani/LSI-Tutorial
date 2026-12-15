with open("Happy_gene_clean.txt", 'r') as f:
    gene = f.read()
    gene.strip()

    gene = gene.replace("\n", "")
    print(gene)
    A = 0
    T = 0
    C = 0
    G = 0
    for nucleotide in gene:
        if nucleotide == "A":
            A = A + 1
        elif nucleotide == "T":
            T += 1
        elif nucleotide == "C":
            C += 1
        elif nucleotide == "G":
            G += 1

    lenght = len(gene)
    print(lenght)
    dic = {'Number of A': A, 'number of B': T, 'number of C': C, 'number of G': G }
    print('The number of As are :' , A)
    print('The number of Ts are :' , T)
    print('The number of Cs are :' , C)
    print('The number of Gs are :' , G)
    print(dic)

    result = open('results.txt', 'w')
    result.write(str(dic))
    




with open("happyGene.txt", 'r') as f:
    gene1 = f.read()
    gene1 = gene1.split("\n")
    gene1 = gene1[1:-2]
    gene1 = ''.join(gene1)
print(gene1)

