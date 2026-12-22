def gc_content(seq):
    seq = seq.upper(). strip()
    if len(seq) == 0:
        return 0.0
    gc = seq.count("G") + seq.count("C")
    return round((gc / len(seq)) * 100, 2)


def reverse_complement(seq):
    seq = seq.upper().strip()
    pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
    comp = "".join(pairs.get(base, "N") for base in seq)
    return comp[::-1]
CODON_TABLE = {
"TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
"CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
"ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
"GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
"TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
"CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
"ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
"GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
"TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
"CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
"AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
"GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
"TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
"CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
"AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
"GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}
def translate_dna(seq):
    seq = seq.upper().strip()
    protein = []
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i+3]
        amino = CODON_TABLE.get(codon, "?")
        if amino == "*":
            break
        protein.append(amino)
    return "".join(protein)





if __name__ == "__main__":
    sample = "ATGCGC"
    print("sequence:", sample)
    print("GC%:", gc_content(sample))
    print("Reverse Complement:", reverse_complement(sample))
    test_dna = "ATGTTCTAA"
    print("Protein:", translate_dna(test_dna))
