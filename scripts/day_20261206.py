"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'sleeps jumps evening the the the river fox lazy over fox the brown fox jumps river dog fox quietly and quietly sun in the lazy over watches quietly near evening over the the brown sleeps fox the near brown the quick the and sleeps river quietly sleeps over the sun and while fox the sun dog'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(5):
        print(f"{word:<12} {count}")
