# Our words: each one is a dictionary (Spanish -> meaning)
words = [
    {"spanish": "hola", "meaning": "hello"},
    {"spanish": "gracias", "meaning": "thank you"},
    {"spanish": "agua", "meaning": "water"},
]

score = 0

for word in words:
    answer =input(f"what does '{word['spanish']}' mean? ")
    if answer.strip().lower() == word["meaning"]:
        print("Correct! ✅")
        score += 1
    else:
        print(f"Wrong. The answer is: {word['meaning']}")

print(f"Your score: {score}/{len(words)}")
