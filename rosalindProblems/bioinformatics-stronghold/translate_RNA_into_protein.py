

'''
The RNA codon table dictates the details regarding the encoding of specific codons into the amino acid alphabet.

Given: An RNA string s
 corresponding to a strand of mRNA (of length at most 10 kbp).

Return: The protein string encoded by s

'''


codon_table = {
    "UUU": "F",
    "UUC": "F",
    "UUA": "L",
    "UUG": "L",

    "UCU": "S",
    "UCC": "S",
    "UCA": "S",
    "UCG": "S",

    "UAU": "Y",
    "UAC": "Y",
    "UAA": "Stop",
    "UAG": "Stop",

    "UGU": "C",
    "UGC": "C",
    "UGA": "Stop",
    "UGG": "W",

    "CUU": "L",
    "CUC": "L",
    "CUA": "L",
    "CUG": "L",

    "CCU": "P",
    "CCC": "P",
    "CCA": "P",
    "CCG": "P",

    "CAU": "H",
    "CAC": "H",
    "CAA": "Q",
    "CAG": "Q",

    "CGU": "R",
    "CGC": "R",
    "CGA": "R",
    "CGG": "R",

    "AUU": "I",
    "AUC": "I",
    "AUA": "I",
    "AUG": "M",

    "ACU": "T",
    "ACC": "T",
    "ACA": "T",
    "ACG": "T",

    "AAU": "N",
    "AAC": "N",
    "AAA": "K",
    "AAG": "K",

    "AGU": "S",
    "AGC": "S",
    "AGA": "R",
    "AGG": "R",

    "GUU": "V",
    "GUC": "V",
    "GUA": "V",
    "GUG": "V",

    "GCU": "A",
    "GCC": "A",
    "GCA": "A",
    "GCG": "A",

    "GAU": "D",
    "GAC": "D",
    "GAA": "E",
    "GAG": "E",

    "GGU": "G",
    "GGC": "G",
    "GGA": "G",
    "GGG": "G"
}

def filereader(filename):
    with open(filename, "r") as file:
        line = file.readline().strip()
    return line

def file_processor(line):
    length = len(line)
    codons = []

    for i in range(0, length, 3):
        codon = line[i:i+3]
        codons.append(codon)
    return codons

def codon_processor(codons):
    acid_list = []
    for i in range(0,len(codons),1):
        amino_acids = codon_table[codons[i]]
        
        if amino_acids == "Stop":
            break

        acid_list.append(amino_acids)
    return(acid_list)

def main():
    line = filereader("rosalind_prot.txt")
    codons = file_processor(line)
    amino_acids = codon_processor(codons)
    print("".join(amino_acids))

main()