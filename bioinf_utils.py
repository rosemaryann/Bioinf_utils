import os

from helpers import fastq, bio_files

def filter_fastq(input_fastq: str,
                 output_fastq: str,
                 gc_bounds=(0, 100),
                 length_bounds=(0, 2**32),
                 quality_threshold: float = 0) -> None:
    """
    Filter FASTQ reads by GC content, length and quality.
    Save filtered reads to the folder
    """

    if not os.path.exists("filtered"):
        os.mkdir("filtered")

    with open(input_fastq, "r") as input_file:
        with open("filtered/" + output_fastq, "w") as output_file:

            record = fastq.read_fastq(input_file)

            while record:
                sequence = record[1].strip()
                quality = record[3].strip()

                if (fastq.check_gc(sequence, gc_bounds)
                    and fastq.check_length(sequence, length_bounds)
                    and fastq.check_quality(quality, quality_threshold)):
                    fastq.write_fastq(output_file, record)

                record = fastq.read_fastq(input_file)

def convert_multiline_fasta_to_oneline(input_fasta: str, output_fasta: str = "oneline.fasta") -> None:
    """Convert multiline FASTA to singleline sequences"""
    records = bio_files.read_fasta(input_fasta)
    bio_files.write_fasta(records, output_fasta)

def parse_blast_output(input_file: str, output_file: str) -> None:
    """Save BLAST hit descriptions in alphabetical order"""
    proteins = bio_files.read_blast(input_file)
    bio_files.write_blast(proteins, output_file)