def isPalindrome(s):
    text = ''.join(c.lower() for c in s if c.isalnum())
    return text == text[::-1]