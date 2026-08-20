import asyncio

async def parol(password):
    updated_password = ""
    for char in password:
        if not char.isdigit():
            updated_password += char
    return updated_password

async def main():
    password = "P@ssw0rd123"
    updated_password = await parol(password)                                            
    print(updated_password)

asyncio.run(main())

