"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'the over dog the over watches jumps dog evening the the the the over the the the sun watches the fox sleeps while and fox lazy the fox the the over quick quick sun lazy dog the brown sun and'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(3):
        print(f"{word:<12} {count}")
