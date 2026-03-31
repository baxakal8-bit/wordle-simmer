import os

def main():
    base_dir = r"c:\Users\Bax\Desktop\wordle simmer"
    html_path = os.path.join(base_dir, "wordle_index.html")
    
    with open(html_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    new_lines = []
    skip_mode = False
    script_injected = False
    
    for line in lines:
        # Inject script tag before the main script
        if '<script>' in line and not script_injected:
            new_lines.append('    <script src="word_lists.js"></script>\n')
            new_lines.append(line)
            script_injected = True
            continue
            
        # Remove wordList definition
        if 'const wordList = [' in line:
            skip_mode = True
            new_lines.append('        // Word lists imported from word_lists.js\n')
            continue
            
        if skip_mode:
            if '];' in line:
                skip_mode = False
            continue
            
        # Update validation logic
        if 'if (guess.length !== 5) {' in line:
            new_lines.append(line)
            new_lines.append('                alert("Please enter a 5-letter word.");\n')
            new_lines.append('                return;\n')
            new_lines.append('            }\n')
            new_lines.append('\n')
            new_lines.append('            if (!allValidWords.has(guess)) {\n')
            new_lines.append('                alert("Not a valid word.");\n')
            new_lines.append('                return;\n')
            # We skip the original body of the if block in the next lines
            continue
            
        # Skip the lines we just replaced manually (the original alert and return)
        if 'alert("Please enter a 5-letter word.");' in line:
            continue
        if 'return;' in line and lines[lines.index(line)-1].strip() == 'alert("Please enter a 5-letter word.");':
            continue
        # The closing brace is handled by my manual insertion, but I need to be careful not to duplicate or lose it.
        # Actually, my manual insertion included the closing brace `}`.
        # So I should skip the original closing brace `}` that corresponds to the `if`.
        # This is getting tricky with line-by-line processing.
        
        # Let's use a simpler replacement for the validation logic using string replacement on the full content
        # But for the wordList, line processing is better.
        
        new_lines.append(line)

    # Re-process for validation logic using string replacement
    content = "".join(new_lines)
    
    old_validation = """            if (guess.length !== 5) {
                alert("Please enter a 5-letter word.");
                return;
            }"""
            
    new_validation = """            if (guess.length !== 5) {
                alert("Please enter a 5-letter word.");
                return;
            }

            if (!allValidWords.has(guess)) {
                alert("Not a valid word.");
                return;
            }"""
            
    if old_validation in content:
        content = content.replace(old_validation, new_validation)
    else:
        print("Warning: Could not find validation logic to update")
        
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print("Updated wordle_index.html")

if __name__ == "__main__":
    main()
