word = input("Enter a word: ")
vowels = "aeiouAEIOU"

for char in word:
    # Check if the character is NOT a vowel
    if char not in vowels:
        print(f"Not a vowel: {char}")
    else:
        print(f"First vowel sound: {char}")
        break