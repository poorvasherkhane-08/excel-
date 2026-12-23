import re

# Function to count word occurrences
def count_word(filename, word):
    with open(filename, "r") as f:
        text = f.read()

    # \b ensures exact word match
    matches = re.findall(rf'\b{word}\b', text, re.IGNORECASE)
    return len(matches)

# Input word from user
file_name = "example.txt"
word = input("Enter word to search: ")

# Call function and display result
count = count_word(file_name, word)
print(f"'{word}' found {count} times in the file.")