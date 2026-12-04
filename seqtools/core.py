COMPLEMENT = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'N': 'N'}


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
