import asyncio

async def soz(word):
    modified_word = ""
    index = 0
    while index < len(word):
        if index < len(word) - 1 and word[index] == 'a' and word[index + 1] == 'b':
            modified_word += '#'
            index += 2  
        else:
            modified_word += word[index]
            index += 1
    return modified_word

async def main():
    word = "cababaca"
    modified_word = await soz(word)
    print(modified_word)

asyncio.run(main())

