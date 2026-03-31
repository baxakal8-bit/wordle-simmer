import os

def main():
    file_path = r"c:\Users\Bax\Desktop\wordle simmer\word_lists.js"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix the double quote issue: "word"", -> "word",
    new_content = content.replace('"",', '",')
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Repaired word_lists.js")

if __name__ == "__main__":
    main()
