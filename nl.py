import nltk
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist

for package, resource in (
    ("punkt_tab", "tokenizers/punkt_tab/english/"),
    ("averaged_perceptron_tagger_eng", "taggers/averaged_perceptron_tagger_eng/"),
):
    try:
        nltk.data.find(resource)
    except LookupError:
        if not nltk.download(package, quiet=True):
            raise RuntimeError(
                f"Unable to download NLTK resource '{package}'. "
                "Check your internet connection and try again."
            )

text = "AI is transforming modern NLP apps."
tokens = word_tokenize(text)

# 1. part-of-speech (POS) Tagging 
pos_tags = nltk.pos_tag(tokens)
print("POS Tags:", pos_tags)
# Output: POS Tags: [('AI', 'NNP'), ('is', 'VBZ'), ('transforming', 'VBG'), ('modern', 'JJ'), ('NLP', 'NNP'), ('apps', 'NNS'), ('.', '.')]

# 2. Word Frequency Count
fdist = FreqDist(tokens)
print("Top Word:", fdist.most_common(1))