import asyncio

async def extract_vowels(text):
    vowels = "aeiouAEIOU"
    extracted_vowels = ""
    index = 0
    while index < len(text):
        if text[index] in vowels:
            extracted_vowels += text[index]
        index += 1
    return extracted_vowels

async def main():
    text = "Bu matnda unli harflar bor."
    extracted_vowels = await extract_vowels(text)
    print(extracted_vowels)

asyncio.run(main())
