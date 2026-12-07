from collections import Counter, defaultdict
import random

sentences = [
    "i like natural language processing",
    "i like natural language models",
    "we study natural language processing",
    "we study statistical language models",
    "natural language models predict words",
    "statistical language models predict words",
]
test_sentences = ["i study statistical language models", "we like natural language processing"]
rng = random.Random(42)

for order in (2, 3):
    width = order - 1
    counts = defaultdict(Counter)
    start = ("<s>",) * width
    for sentence in sentences:
        tokens = start + tuple(sentence.split()) + ("</s>",)
        for index in range(width, len(tokens)):
            counts[tokens[index - width:index]][tokens[index]] += 1

    context = ("language",) if order == 2 else ("natural", "language")
    total = counts[context].total()
    print(f"\n{order}-gram probabilities after {' '.join(context)!r}:")
    for word, count in counts[context].most_common():
        print(f"  {word}: {count / total:.3f}")

    context, generated = start, []
    for _ in range(15):
        next_words = counts.get(context)
        if not next_words:
            break
        word = rng.choices(list(next_words), weights=list(next_words.values()))[0]
        if word == "</s>":
            break
        generated.append(word)
        context = (context + (word,))[-width:]
    print("Generated:", " ".join(generated))

    unseen = total = 0
    for sentence in test_sentences:
        tokens = start + tuple(sentence.split()) + ("</s>",)
        for index in range(width, len(tokens)):
            unseen += counts.get(tokens[index - width:index], {}).get(tokens[index], 0) == 0
            total += 1
    print(f"Unseen test transitions: {unseen}/{total}")
