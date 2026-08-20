import asyncio

async def tekshirish(text):
    unique_characters = ""
    index = 0
    while index < len(text):
        if text[index] not in unique_characters:
            unique_characters += text[index]
        index += 1
    return unique_characters

async def main():
    text = "programming"
    unique_text = await tekshirish(text)
    print(unique_text)

asyncio.run(main())

