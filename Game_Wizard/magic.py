# Word Wizard
def magic_banner(func):
    def wrapper(text):
        print("\n Welcome to the Word Wizard..")
        result = func(text)
        print("Magic has been Happened")
        return result
    return wrapper

# Generator 
def spell_generator(words):
    for word in words:
        yield f"Spell cast using words: {word}"

@magic_banner
def word_wizard(text):
    # Str Operations
    print(f"Original Text: {text}")
    print(f"Length of text: {len(text)}")
    print(f"Reversed: {text[::-1]}")
    print(f"UpperCased: {text.upper()}")
    print(f"LowerCased: {text.lower()}")
    print()

    # Split
    words = text.split()
    print(f"Words: {words}")
    print("'magic' in text?", 'magic' in text.lower())
    print()

    # Lambda 
    long_words = list(filter(lambda w: len(w) > 4, words))
    capit = list(map(lambda w: w.capitalize(), words))
    print(f"Long Words: {long_words}")
    print(f"Capitalized Words: {capit}")
    print()

    # List Comprehention
    word_length = [len(w) for w in words]
    print(f"Word Length: {word_length}")
    print()

    # Set
    unique_words = set(words)
    print(f"Unique Words: {unique_words}")
    print()

    # Dict
    stats = {
        "total_words": len(words),
        "unique_words": len(unique_words),
        "long_words": len(long_words)
    }
    print("\n STATS")
    for key, value in stats.items():
        print(f"{key} : {value}")
    print()

    # Generator in Action
    print("\n Spell Event..")
    for spell in spell_generator(long_words):
        print(spell)
    print()

# Entry
if __name__ == "__main__":
    user_text = input("Enter your Sentence: \n")
    word_wizard(user_text)