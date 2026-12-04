COMPLEMENT = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'N': 'N'}

BASES = "TCAG"
AMINO_ACIDS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"

CODON_TABLE = {}
i = 0
for first in BASES:
    for second in BASES:
        for third in BASES:
            codon = first + second + third  # glue the three letters together
            CODON_TABLE[codon] = AMINO_ACIDS[i]
            i += 1                          # move the counter on


def gc_content(sequence: str) -> float:
    """Calculate the GC content of a DNA sequence."""

    if not sequence:
        raise ValueError("The input sequence cannot be empty.")

    sequence = sequence.upper()
    gc_count = sequence.count('G') + sequence.count('C')
    return gc_count / len(sequence)


def reverse_complement(sequence: str) -> str:
    """Return the reverse complement of a DNA sequence."""

    if not sequence:
        raise ValueError("The input sequence cannot be empty.")

    sequence = sequence.upper()

    reverse_sequence = []
    for base in sequence:
        complement_base = COMPLEMENT.get(base)
        if complement_base is None:
            raise ValueError(f"Invalid base in sequence: {base!r}")
        reverse_sequence.append(complement_base)

    return ''.join(reverse_sequence[::-1])


def translate(sequence: str) -> str:
    """Translate a DNA sequence into amino acids."""

    if not sequence:
        raise ValueError("The input sequence cannot be empty.")

    if len(sequence) < 3:
        raise ValueError("The input sequence must contain at least one full codon (3 bases).")

    sequence = sequence.upper()

    amino_acid_sequence = []
    for i in range(0, len(sequence) - 2, 3):
        codon = sequence[i:i+3]
        amino_acid = CODON_TABLE.get(codon)

        if "N" in codon:
            amino_acid_sequence.append("X")
        elif amino_acid is None:
            raise ValueError(f"The codon is not valid: {codon!r}")
        else:
            amino_acid_sequence.append(amino_acid)

        if amino_acid == "*":
            break

    return ''.join(amino_acid_sequence)
