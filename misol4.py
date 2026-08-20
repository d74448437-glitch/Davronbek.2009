import asyncio

async def matn(text):
    processed_text = ""
    index = 0
    while index < len(text):
        char = text[index]
        if char != ' ':
            processed_text += char.lower()
        index += 1
    return processed_text

async def main():
    text = "Bu Matn Katta Harflar va Bo'sh Joylar bor."
    processed_text = await matn(text)
    print(processed_text)

asyncio.run(main())

