import asyncio

async def ism(name):
    cleaned_name = ""
    index = 0
    while index < len(name):
        if not name[index].isdigit():
            cleaned_name += name[index]
        index += 1
    return cleaned_name

async def main():
    name = "John123"
    cleaned_name = await ism(name)
    print(cleaned_name)

asyncio.run(main())

