paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n----- TEXT REPORT -----")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Character count:", len(paragraph))

# Character breakdown
upper = lower = digits = spaces = special = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome words:")
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed words
print("\nReversed words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked preview:")
print(paragraph[:5] + "*" * max(0, len(paragraph) - 5))

# Password security check
score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n----- PASSWORD REPORT -----")
print("Password length:", len(password))
print("Strength score:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
