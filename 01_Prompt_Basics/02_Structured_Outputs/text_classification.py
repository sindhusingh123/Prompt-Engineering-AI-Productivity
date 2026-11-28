# Text Classification Example

text = input("Enter a sentence: ")

if "happy" in text.lower() or "love" in text.lower():
    category = "Positive"
elif "sad" in text.lower() or "hate" in text.lower():
    category = "Negative"
else:
    category = "Neutral"

print("Input Text:", text)
print("Category:", category)
