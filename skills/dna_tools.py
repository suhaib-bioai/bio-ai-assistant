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


if __name__ == "__main__":
    sample = "ATGCGC"
    print("sequence:", sample)
    print("GC%:", gc_content(sample))
    print("Reverse Complement:", reverse_complement(sample))