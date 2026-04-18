# If message contains:

# many links OR
# suspicious words

# Then spam = True

many_links = True
suspicious_words = False

is_spam = many_links or suspicious_words
print(is_spam)
