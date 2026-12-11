"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'the quietly the and dog evening sun near sleeps fox dog watches over quick river jumps while river in watches watches fox and dog quietly the dog the and the jumps quick jumps dog the'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(4):
        print(f"{word:<12} {count}")
