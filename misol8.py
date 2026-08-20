import asyncio

async def remove_middle_character(word):
    if len(word) % 2 == 0:
        return word  
    else:
        middle_index = len(word) // 2
        modified_word = ""
        index = 0
        while index < len(word):
            if index != middle_index:
                modified_word += word[index]
            index += 1
        return modified_word

async def main():
    word = "example"
    modified_word = await remove_middle_character(word)
    print(modified_word)

asyncio.run(main())

