import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Ensure required NLTK data is available (downloads quietly if missing)
for pkg in (
    "punkt", 
    "punkt_tab", 
    "averaged_perceptron_tagger", 
    "averaged_perceptron_tagger_eng"
):
    nltk.download(pkg, quiet=True)

def tokenize_and_tag(text):
    """
    Tokenizes the input text and applies Part-of-Speech (POS) tagging.

    Args:
        text (str): The sentence or paragraph to process.

    Returns:
        list of tuples: Each tuple contains (word, POS_tag).
    """
    words = word_tokenize(text)       # Break text into words
    return pos_tag(words)             # Assign POS tags

if __name__ == "__main__":
    text = "Natural language processing enables computers to understand human language."
    print("Words and their POS tags:")
    for word, tag in tokenize_and_tag(text):
        print(word, tag)
