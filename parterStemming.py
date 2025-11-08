# Simple Porter Stemmer Implementation
def simple_porter_stemmer(word):

    word = word.lower()  # Convert to lowercase
    
    # Step 1: Remove plurals
    if word.endswith('sses'):
        word = word[:-2]  # "dresses" → "dress"
    elif word.endswith('ies'):
        word = word[:-3] + 'i'  # "ponies" → "poni"
    elif word.endswith('ss'):
        pass  # Keep as is: "stress" → "stress"
    elif word.endswith('s'):
        word = word[:-1]  # "cats" → "cat"
    
    # Step 2: Remove -ed, -ing
    if word.endswith('eed'):
        if len(word) > 3:
            word = word[:-1]  # "agreed" → "agree"
    elif word.endswith('ed'):
        if len(word) > 2:
            word = word[:-2]  # "played" → "play"
    elif word.endswith('ing'):
        if len(word) > 3:
            word = word[:-3]  # "running" → "runn"
            # Fix: "running" → "runn" → "run"
            if word.endswith('nn'):
                word = word[:-1]
    
    # Step 3: Replace -y with -i
    if word.endswith('y') and len(word) > 2:
        word = word[:-1] + 'i'  # "happy" → "happi"
    
    # Step 4: Remove common suffixes
    suffixes = ['ational', 'tional', 'tion', 'ator', 'alism', 'ness', 'ful', 'ous']
    for suffix in suffixes:
        if word.endswith(suffix):
            word = word[:-len(suffix)]
            break
    
    return word


# Test the stemmer
test_words = [
    "running", "runs", "ran", "runner",
    "fishing", "fished", "fisher",
    "ponies", "cats", "dresses",
    "played", "playing", "player",
    "happiness", "happily", "happy",
    "beautiful", "beautifully"
]

print("Testing Simple Porter Stemmer")
print("=" * 40)
print(f"{'Original Word':<20} → {'Stemmed'}")
print("-" * 40)

for word in test_words:
    stemmed = simple_porter_stemmer(word)
    print(f"{word:<20} → {stemmed}")