# Question: Create a dictionary of Hindi words with English meanings and look up a word safely.
words = {"paani": "water", "kitab": "book", "suraj": "sun", "ghar": "home"}
w = input("Enter Hindi word: ").strip().lower()
print("Meaning:", words.get(w, "Word not found"))
