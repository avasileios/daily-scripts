"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'the lazy dog the fox the brown quick evening in and dog the dog jumps the fox the quick jumps river brown river quick river river quick while quietly fox the brown jumps fox evening sun the dog quick the the lazy the in jumps sun jumps the dog fox river watches fox'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(3):
        print(f"{word:<12} {count}")
