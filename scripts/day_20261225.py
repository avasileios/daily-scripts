"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'brown fox river the the lazy the evening jumps quick brown the the dog dog quietly river watches fox sleeps the near the the river quietly quietly brown over sun while brown the and fox near dog fox river sun the while in in watches brown fox over dog dog fox watches sleeps over the dog the river'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(4):
        print(f"{word:<12} {count}")
