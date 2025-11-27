import pronouncing
import random

def get_rhyme_phonemes(word, n_phonemes=None):
    """Extracts the phonetic sequence of the word and keeps the last n_phonemes to define the rhyme sound."""
    
    # remove punctuation from the word
    modified_word = ''.join(char for char in word if char.isalpha())
    # get all phonetic pronunciations
    phones_list = pronouncing.phones_for_word(modified_word)

    if not phones_list:
        return 'N/A'

    # use the first pronunciation (most common)
    phones = phones_list[0].split()
    
    # get the last 'n_phonemes' phone syllables of the word
    if n_phonemes == 0:
        raise Exception("n_phones must be greater than zero.")
    if n_phonemes is None or n_phonemes > len(phones):
        n_phonemes = len(phones)
    
    phonemes_key = " ".join(phones[len(phones)-n_phonemes:])
    return phonemes_key

def read_poem_lines(file_path):
    with open(file_path, 'r') as f:
        return f.readlines()

def create_rhyme2lines(poem_lines, n_phonemes=None):
    """Reads all of the poem lines and creates a dictionary that maps rhyme sounds to lines that end with that rhyme."""
    rhyme2lines = {}
        
    for line in poem_lines:
        clean_line = line.strip().lower()
        words = clean_line.split()

        if words:
            final_word = words[-1]            
            rhyme_key = get_rhyme_phonemes(final_word, n_phonemes)
            if rhyme_key == 'N/A':
                continue
            
            # get the rhyme list and add this line
            rhyme2lines[rhyme_key] = rhyme2lines.get(rhyme_key, [])
            rhyme2lines[rhyme_key].append(line.strip())
    
    return rhyme2lines

def generate_poem(rhyme2lines, pattern):
    """Generates a rhyming poem based on the given pattern."""
    unique_patterns = {}
    for char in pattern:
        if char == ' ':
            continue
        unique_patterns[char] = unique_patterns.get(char, 0)
        unique_patterns[char] += 1
    
    rhymes_per_char = {}
    unique_rhymes = set()
    
    # For each unique character (rhyme) in the pattern, select a random sample of rhyming lines from the rhyme2lines pool
    for char, count in unique_patterns.items():
        # make sure the rhyme has not been used yet and contains enough lines to cover the pattern
        available_rhymes = {k: v for k, v in rhyme2lines.items() if k not in unique_rhymes and len(v) >= count}
        random_rhyme = random.choice(list(available_rhymes.keys()))
        unique_rhymes.update(random_rhyme)
        
        # From this rhyme, select 'count' number of lines to add to the poem
        rhyme_lines = random.sample(rhyme2lines[random_rhyme], count)
        rhymes_per_char[char] = rhyme_lines
    
    # Initialize the poem
    poem = []
    for char in pattern:
        if char == ' ': # Add a blank line for spaces in the pattern
            poem.append('')
            continue
        line = rhymes_per_char[char].pop()
        poem.append(line)
    
    return '\n'.join(poem)
    
if __name__ == "__main__":
    FILE_PATH = 'poetry_lines_10k.txt'
    PATTERN = 'AA BB CC'
    N_PHONEMES = 2
    poem_lines = read_poem_lines(FILE_PATH)
    rhyme2lines = create_rhyme2lines(poem_lines, n_phonemes=N_PHONEMES)
    
    print('==================================')
    print('Generating Poem with structure:')
    print(f'[{PATTERN}]'.center(38-len(PATTERN)))
    print('==================================')
    print()
    poem = generate_poem(rhyme2lines, PATTERN)
    print(poem)
