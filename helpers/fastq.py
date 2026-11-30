def read_fastq(file) -> list[str]:
    """Read one FASTQ record"""
    header = file.readline()

    if header == "":
        return []

    sequence = file.readline()
    separator = file.readline()
    quality = file.readline()

    return [header, sequence, separator, quality]

def write_fastq(file, record: list[str]) -> None:
    """Write one FASTQ record"""
    file.writelines(record)

def check_bounds(value: float, bounds) -> bool:
    """Check bounds"""
    if isinstance(bounds, (int, float)):
        bounds = (0, bounds)
    return bounds[0] <= value <= bounds[1]

def check_gc(sequence: str, gc_bounds) -> bool:
    """Check GC in a sequence"""
    sequence = sequence.upper()
    gc = (sequence.count("G") + sequence.count("C")) / len(sequence) * 100
    return check_bounds(gc, gc_bounds)

def check_length(sequence: str, length_bounds) -> bool:
    """Check the length of a sequence"""
    return check_bounds(len(sequence), length_bounds)

def check_quality(quality: str, quality_threshold: float) -> bool:
    """Check the mean Phred+33 quality of a read"""
    scores = []
    for symbol in quality:
        scores.append(ord(symbol) - 33)
    mean_quality = sum(scores) / len(scores)
    return mean_quality >= quality_threshold