"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'river the the dog fox sun evening fox brown and the quick sun quick dog quietly watches the near evening brown over the sun watches quick the the near the evening over the watches the river and brown evening watches brown the quick over jumps the the the lazy quietly lazy sun sleeps and lazy'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(4):
        print(f"{word:<12} {count}")
