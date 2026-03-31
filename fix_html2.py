# This script will find where analyzeWord should be and insert it properly

with open(r"c:\Users\Bax\Desktop\wordle simmer\wordle_index.html", 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with the orphaned code and remove it
new_lines = []
skip_next = 0
for i, line in enumerate(lines):
    # Skip the orphaned for loop (lines 479-483)
    if 'for (let char of pattern)' in line and i > 400:
        # Skip this and the next few lines until we hit the closing brace
        skip_next = 5
        continue
    
    if skip_next > 0:
        skip_next -= 1
        continue
    
    # Insert the analyzeWord function before "// Calculate Shannon Entropy"
    if '// Calculate Shannon Entropy' in line and i > 400:
        # Insert the complete analyzeWord function here
        new_lines.append('''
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

''')
    
    new_lines.append(line)

# Write back
with open(r"c:\Users\Bax\Desktop\wordle simmer\wordle_index.html", 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Reconstructed analyzeWord function")
