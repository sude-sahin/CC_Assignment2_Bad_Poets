## Prerequisites

To run this script, you can install the necessary external libraries using pip:

```bash
pip install -r requirements.txt
```

---

## How It Works

The script operates in two main stages:

### Stage 1: Data Preparation (The Filtering Loop)

This section reads the compressed input file (`gutenberg-poetry-v001.ndjson.gz`), filters the data, and saves a cleaned subset to a local file (`extracted_poetry_lines.txt`). A limit can be set for the size of the final cleaned data set.

The filtering skips the lines that are:
- Not in English.
- Too short (less than 5 characters).
- Too long (more than 30 characters).
- Written entirely in uppercase (likely a title or heading).
- Ending in a non-letter character (like punctuation).


A version of 10k cleaned lines is already prepared in the `poetry_lines_10k.txt` file.

### Stage 2: Poem Generation (The Functions)

The main function generates a poem by mapping phonetic sounds.

1.  **`def read_poem_lines`**: Loads the filtered lines from the generated text file.
2.  **`def get_rhyme_phonemes`**: This is the core rhyming function. It takes the last word of a line, removes punctuation, and uses the `pronouncing` library to get the phonetic code of the last `n` phonemes. This code defines the rhyme.
3.  **`def create_rhyme2lines`**: Creates a dictionary where the key is the phonetic rhyme code and the value is a list of all lines that share that rhyme.
4.  **`def generate_poem`**:
Takes a rhyming pattern (e.g. `ABAB`) and for each unique letter (A, B, C, etc.), selects a random unused rhyme key from the dictionary. It then selects the required number of random lines (e.g. two for 'A', two for 'B') and constructs the final poem.

## How to Run

Run `gen.py` by specifying:
1. `FILE_PATH`: the txt file with the inspiring set (generated from the provided script, or other)
2. `PATTERN`: the rhyme pattern of the generated poem (eg. `'ABAB CDCD'`)
3. `N_PHONEMES`: an integer to group lines based on the sound of the last `n` phonemes of their last word

Then call the script:
```bash
python gen.py
```

The script will print the generated poem to the console.