"""Daily experiment: word frequency"""
from collections import Counter

if __name__ == "__main__":
    text = 'fox quick while watches the while near over the dog while while river in river the over watches jumps jumps watches fox evening evening sleeps quick lazy near quietly the the evening near in the brown evening fox and while brown the the sleeps in lazy the quick'
    words = [w.strip(".,!?;:()[]").lower() for w in text.split()]
    for word, count in Counter(words).most_common(6):
        print(f"{word:<12} {count}")
