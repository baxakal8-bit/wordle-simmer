import os
import re

def extract_word_list(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract wordList array
    match = re.search(r'const wordList = \[\s*([\s\S]*?)\s*\];', content)
    if not match:
        print("Could not find wordList in html")
        return []
    
    words_text = match.group(1)
    words = []
    for line in words_text.split('\n'):
        line = line.strip()
        if not line: continue
        # Remove trailing comma first
        if line.endswith(','):
            line = line[:-1]
        # Remove quotes
        line = line.strip('"').strip("'")
        if line:
            words.append(line)
    return words

def read_valid_guesses(parts_dir):
    words = []
    for i in range(1, 6):
        path = os.path.join(parts_dir, f'valid_guesses_part{i}.txt')
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                part_words = [line.strip() for line in f if line.strip()]
                words.extend(part_words)
        else:
            print(f"Warning: {path} not found")
    return words

def main():
    base_dir = r"c:\Users\Bax\Desktop\wordle simmer"
    html_path = os.path.join(base_dir, "wordle_index.html")
    
    word_list = extract_word_list(html_path)
    valid_guesses = read_valid_guesses(base_dir)
    
    print(f"Found {len(word_list)} answers")
    print(f"Found {len(valid_guesses)} valid guesses")
    
    output_path = os.path.join(base_dir, "word_lists.js")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("// Curated list of possible Wordle answers\n")
        f.write("const wordList = [\n")
        for word in word_list:
            f.write(f'    "{word}",\n')
        f.write("];\n\n")
        
        f.write("// Additional valid guesses (not answers)\n")
        f.write("const validGuesses = [\n")
        for word in valid_guesses:
            f.write(f'    "{word}",\n')
        f.write("];\n\n")
        
        f.write("// Combined set for fast validation\n")
        f.write("const allValidWords = new Set([...wordList, ...validGuesses]);\n")
        
    print(f"Written to {output_path}")

if __name__ == "__main__":
    main()
