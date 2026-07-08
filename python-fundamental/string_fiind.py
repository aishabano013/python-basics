text = input("Enter a sentence: ")

word = input("Enter a word to search: ")

position = text.find(word)

if position == -1:
    print("Word not found")
else:
    print("Word found at index", position)
