# Bioinf_utils

Simple bioinformatics utilities for working with FASTQ, FASTA and BLAST files.

## Installation

Clone the repository and open the project directory. No additional libraries are required.

## Usage

### FASTQ filtering

Filter reads by GC content, length and mean Phred+33 quality. The output is saved in the `filtered` folder.

```python
from bioinf_utils import filter_fastq

filter_fastq("input.fastq", "output.fastq",
             gc_bounds=(40, 60),
             length_bounds=(50, 150),
             quality_threshold=30)
```

### FASTA conversion

Convert multiline FASTA sequences to singleline sequences.

```python
from bioinf_utils import convert_multiline_fasta_to_oneline

convert_multiline_fasta_to_oneline("input.fasta", "output.fasta")
```

If the output file is not specified, the result is saved as `oneline.fasta`.

### BLAST parsing

Extract the first hit description for each query and save the results in alphabetical order.

```python
from bioinf_utils import parse_blast_output

parse_blast_output("blast_results.txt", "proteins.txt")
```