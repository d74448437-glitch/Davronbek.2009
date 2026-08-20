import asyncio

async def convert_to_uppercase_if_vowels_only(word):
    vowels = "aeiouAEIOU"
    if all(char in vowels for char in word):
        return word.upper()
    return word

async def main():
    word = "aeiou"
    modified_word = await convert_to_uppercase_if_vowels_only(word)
    print(modified_word)

asyncio.run(main())
