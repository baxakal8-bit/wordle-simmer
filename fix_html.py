"""
This script fixes the corrupted wordle_index.html by reconstructing the analyzeWord function
with proper validation logic.
"""

# Read the current file
with open(r"c:\Users\Bax\Desktop\wordle simmer\wordle_index.html", 'r', encoding='utf-8') as f:
    content = f.read()

# Find where the corruption starts (after initializeEntropyCacheChunked function)
# The corruption appears to be around line 478-483 where there's orphaned code

# Define the correct analyzeWord function with validation
analyze_word_function = '''
        // Start processing
        setTimeout(processChunk, 100);
    }

    function analyzeWord() {
        const guessInput = document.getElementById("guess");
        const guess = guessInput.value.toLowerCase();

        if (guess.length !== 5) {
            alert("Please enter a 5-letter word.");
            return;
        }

        // Validate that the word is in our valid word list
        if (!allValidWords.has(guess)) {
            alert("Not a valid word.");
            return;
        }

        // Store for auto-refresh logic
        lastAnalyzedWord = guess;

        // This is fast enough to do on-demand
        const patternCounts = {};
        let totalGreens = 0;
        let totalYellows = 0;

        for (let word of wordList) {
            const pattern = getPattern(guess, word);
            patternCounts[pattern] = (patternCounts[pattern] || 0) + 1;

            // Count greens and yellows for average outcome
            for (let char of pattern) {
                if (char === '2') totalGreens++;
                else if (char === '1') totalYellows++;
            }
        }
'''

# Find the corrupted section and replace it
import re

# Pattern to find the corrupted section
pattern = r'(setTimeout\(processChunk, 0\);\s+\}\s+else\s+\{.*?}\s+}\s+)(for\s+let\s+char\s+of\s+pattern.*?}\s+}\s+)(//\s+Calculate\s+Shannon\s+Entropy)'

replacement = analyze_word_function + r'\n\n        \3'

fixed_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Write the fixed content
with open(r"c:\Users\Bax\Desktop\wordle simmer\wordle_index.html", 'w', encoding='utf-8') as f:
    f.write(fixed_content)

print("Fixed wordle_index.html")
