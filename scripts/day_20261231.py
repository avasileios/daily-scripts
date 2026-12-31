"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'quick the near river sleeps river river brown evening evening dog evening quick fox over dog fox river the the fox the quick evening river sleeps in near brown dog fox over dog and evening jumps fox near the the the the brown the watches brown quick'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(6):
        print(f"{word:<12} {count}")
