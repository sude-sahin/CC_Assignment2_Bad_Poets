import nltk
# nltk.download('brown')
# nltk.download('gutenberg')
# nltk.download('punkt')
# nltk.download('averaged_perceptron_tagger')
# nltk.download('averaged_perceptron_tagger_eng')
import random
import pronouncing
import syllapy


# NLTK + pronouncing + syllapy + template + some rhyme scheme
# Rhyming Quatrains
# 4-line poems with a random rhyme pattern from described patterns ABAB, AABB etc


def load_words():
    vocab = set()
    for word in nltk.corpus.gutenberg.words():
        # skip things that are not words
        if not word.isalpha():
            continue
        
        # skip very long, uncommon words
        if len(word) > 10:
            continue
        
        # to count syllables check if it has pronouncing data 
        if pronouncing.phones_for_word(word):
            vocab.add(word.lower())

    return vocab     

def category_definition(vocab):
    nouns = []
    verbs = []
    adjs = []
    advs = []
    
    tagged_words = nltk.pos_tag(vocab)
    
    for word, tag in tagged_words:
        if tag.startswith("NN"):
            nouns.append(word)
        elif tag.startswith("VB"):
            verbs.append(word)
        elif tag.startswith("JJ"):
            adjs.append(word)
        elif tag.startswith("RB"):
            advs.append(word)
            
    return nouns, verbs, adjs, advs

def syllable_count(vocab):
    dict = {}
    
    for word in vocab:
        dict[word] = syllapy.count(word)
    
    return dict

def build_line(template, target_syll_count, syll_dict, word_lists, end_word):
     # syllables for end word:
    end_syll = syll_dict.get(end_word)
    
    if end_syll is None or end_syll > target_syll_count:
        return None  
    
    remaining = target_syll_count - end_syll
    
    chosen_words = []
    # fill parts of speech except end
    for pos in template:
        possible_words = word_lists[pos]
        valid_words = []
        for word in possible_words:
            if syll_dict.get(word) is not None and syll_dict[word] <= remaining:
                valid_words.append(word)
        
        if len(valid_words) == 0:   
            return None
        
        added_word = random.choice(valid_words)
        chosen_words.append(added_word)
        remaining -= syll_dict[added_word]
        
    # syllable count was not matched  
    if remaining != 0:
        return None
    
    line = " ".join(chosen_words + [end_word])
    return line

def choose_rhyme_word(base_rhyme, used):
    rhymes = pronouncing.rhymes(base_rhyme)
    
    useable_rhymes = []
    
    for rhyme in rhymes:
        if rhyme not in used:
            useable_rhymes.append(rhyme)
    
    if len(useable_rhymes) == 0:
        return None
    
    chosen_word = random.choice(useable_rhymes)
    used.add(chosen_word)
    
    return chosen_word

def generate_poem(nouns, syll_dict, templates, word_lists, rhyme_sequence, target_syllables = 8):
    base_rhyme_A= random.choice(nouns)
    base_rhyme_B = random.choice(nouns)
    
    used_A = set()
    used_B = set()
    
    end_A_1 = choose_rhyme_word(base_rhyme_A, used_A)
    end_A_2 = choose_rhyme_word(base_rhyme_A, used_A)

    end_B_1 = choose_rhyme_word(base_rhyme_B, used_B)
    end_B_2 = choose_rhyme_word(base_rhyme_B, used_B)
    
    rhyme_scheme = []
    A_count = 0
    B_count = 0
    for char in rhyme_sequence:
        if char == 'A':
            if A_count == 0:
                rhyme_scheme.append(end_A_1)
            else:
                rhyme_scheme.append(end_A_2)
            A_count += 1
        if char == 'B':
            if B_count == 0:
                rhyme_scheme.append(end_B_1)
            else:
                rhyme_scheme.append(end_B_2)
            B_count += 1
    
    poem_lines = []
    
    for end_word in rhyme_scheme:
        line = None
        attempts = 0

        while line is None and attempts < 1000:
            template = random.choice(templates)
            line = build_line(template, target_syllables, syll_dict, word_lists, end_word)
            attempts += 1

        if line is None:
            return None

        poem_lines.append(line)
        
    return "\n".join(poem_lines)
    
def main():
    vocab = load_words()   
    nouns, verbs, adjs, advs = category_definition(vocab)
    # keep only nouns that have at least 3 rhymes
    syll_dict = syllable_count(vocab)
   
    templates = [
        ["det", "adj", "noun", "verb"],
        ["adj", "noun", "verb"],
        ["det", "noun", "verb"],
        ["adj", "noun"],
        ["noun", "verb", "adv"]
    ]
    
    word_lists = {
        "adj": adjs,
        "noun": nouns,
        "verb": verbs,
        "adv": advs,
        "det": ["the", "a", "this", "that"]
    }

    quatrain_rhymes = ["ABAB", "AABB", "ABBA", "AAAA"]

    # randomly pick a rhyme pattern
    rhyme_pattern = random.choice(quatrain_rhymes)
    print("Chosen rhyme pattern:", rhyme_pattern)

    poem = None
    attempts = 0

    # try a few times in case generation fails
    while poem is None and attempts < 1000:
        poem = generate_poem(nouns, syll_dict, templates, word_lists, rhyme_pattern)
        attempts += 1

    if poem is None:
        print("Could not generate a poem.")
    else:
        print("\nGenerated poem:\n")
        print(poem)
        
if __name__ == "__main__":
    main()
    
    
# notes given by chatgpt
#  --> It reads like a Markov chain that swallowed Wikipedia and then sneezed.