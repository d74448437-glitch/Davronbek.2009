import asyncio

async def all_digits(text):
    if text.isdigit():
        reversed_text = ""
        index = len(text) - 1
        while index >= 0:
            reversed_text += text[index]
            index -= 1
        return reversed_text
    return text

async def main():
    text = "123456789"
    reversed_text = await all_digits(text)
    print(reversed_text)

asyncio.run(main())

