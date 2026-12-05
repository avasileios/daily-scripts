"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'the the the dog dog jumps quietly the quietly fox fox the the jumps lazy lazy dog lazy over quietly the the near the near the in the the quietly near lazy in fox'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(5):
        print(f"{word:<12} {count}")
