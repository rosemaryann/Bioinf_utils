def read_fasta(input_fasta: str) -> list:
    """Read headers and sequences from a FASTA file"""
    records = []
    header = ""
    sequence = ""

    with open(input_fasta, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith(">"):
                if header != "":
                    records.append([header, sequence])
                header = line
                sequence = ""
            else:
                sequence += line

    if header != "":
        records.append([header, sequence])

    return records

def write_fasta(records: list, output_fasta: str) -> None:
    """Write records with sequences on single lines."""
    with open(output_fasta, "w") as file:
        for header, sequence in records:
            file.write(header + "\n")
            file.write(sequence + "\n")

def read_blast(input_file: str) -> list:
    """Read the first hit description for each query."""
    proteins = []
    with open(input_file, "r") as file:
        for line in file:
            if line.startswith("Description"):
                end = line.index("Name")
                hit = file.readline()
                protein = hit[:end].strip()
                proteins.append(protein)

    return proteins

def write_blast(proteins: list, output_file: str) -> None:
    """Write sorted protein descriptions to a file"""
    proteins.sort()
    with open(output_file, "w") as file:
        for protein in proteins:
            file.write(protein + "\n")