def character_frequency(text: str) -> dict:
    freq = {}
    for char in text:
        if char != " ":
            freq[char] = freq.get(char, 0) + 1
    return freq
if __name__ == "__main__":
    print(character_frequency("text"))
