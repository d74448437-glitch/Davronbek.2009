import asyncio

async def convert_name_if_ends_with_a(name):
    if name.endswith('a'):
        return name.lower()
    return name

async def main():
    name = "Anna"
    modified_name = await convert_name_if_ends_with_a(name)
    print(modified_name)

asyncio.run(main())

