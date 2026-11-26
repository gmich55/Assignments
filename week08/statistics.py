filename = "/Users/george/Desktop/college/IntroToPy/Assignments/week08/words.txt"

with open(filename, "r") as file:
    text = file.read()

words = text.split()
numwords = len(words)

numchars = len(text)

alphabet = "abcdefghijklmnopqrstuvwxyz"
lower_text = text.lower()

print("Number of words:", numwords)
print("Number of characters:", numchars)
print("Letter counts:")
for letter in alphabet:
    print(letter, ":", lower_text.count(letter))
