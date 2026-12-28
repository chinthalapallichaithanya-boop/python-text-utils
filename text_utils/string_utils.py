def is_palindrome(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1

    return True


def character_frequency(text):
    frequency = {}

    for char in text:
        if char == " ":
            continue

        char = char.lower()
        frequency[char] = frequency.get(char, 0) + 1

    return frequency