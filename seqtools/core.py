def gc_content(sequence: str) -> float:
    """
    Calculate the GC content of a DNA sequence.
    """
    if not sequence:
        raise ValueError("The input sequence cannot be empty.")

    sequence = sequence.upper()
    gc_count = sequence.count('G') + sequence.count('C')
    return gc_count / len(sequence)

    
    