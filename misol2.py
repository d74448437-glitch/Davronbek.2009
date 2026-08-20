import asyncio

async def truncate_text(text):
    truncated_text = ""
    index = 0
    while index < len(text) and index < 10:
        truncated_text += text[index]
        index += 1
    return truncated_text

async def main():
    text = "Bu matn 10 belgidan uzun."
    truncated_text = await truncate_text(text)
    print(truncated_text)

asyncio.run(main())

