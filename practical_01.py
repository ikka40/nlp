from nltk import pos_tag
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import TreebankWordTokenizer

text = input("Enter an English sentence: ").strip()
if not text:
    raise SystemExit("Please enter a sentence.")

tokens = TreebankWordTokenizer().tokenize(text)
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()
wordnet_tags = {"J": "a", "N": "n", "V": "v", "R": "r"}

words = []
lemmas = []
# Tag the full sentence so surrounding words help identify each part of speech.
for token, tag in pos_tag(tokens):
    word = token.lower()
    if word.isalpha() and word not in stop_words:
        words.append(word)
        lemmas.append(lemmatizer.lemmatize(word, wordnet_tags.get(tag[0], "n")))

print("Tokens:", [token.lower() for token in tokens])
print("After stopword removal:", words)
print("Stems:", [stemmer.stem(word) for word in words])
print("Lemmas:", lemmas)
