import json
import random

def load_words():
    with open('words.json', 'r') as f:
        return json.load(f)

def play_quiz(level_name, words):
    print(f"\n--- {level_name} ---")
    score = 0
    
    for english, tagalog in words.items():
        attempts = 3
        while attempts > 0:
            guess = input(f"Translate '{english}': ").strip()
            
            if guess.lower() == tagalog.lower():
                print("Correct! ✨")
                score += 1
                break
            else:
                attempts -= 1
                if attempts > 0:
                    hint = tagalog[:2] # Shows the first two letters as a hint
                    print(f"Wrong. Try again! Hint: Starts with '{hint}...' ({attempts} left)")
                else:
                    print(f"Out of tries. The answer was: {tagalog}")
    
    print(f"\nLevel Complete! Final Score: {score}/{len(words)}")

def main():
    data = load_words()
    print("Welcome to Tagalog Tutor!")
    
    for i, level in enumerate(data.keys(), 1):
        print(f"{i}. {level}")
        
    choice = int(input("\nSelect a level number: ")) - 1
    level_list = list(data.keys())
    
    if 0 <= choice < len(level_list):
        selected_level = level_list[choice]
        play_quiz(selected_level, data[selected_level])
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()