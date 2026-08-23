def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

text = input("Enter a word or phrase: ")

if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a palindrome")
