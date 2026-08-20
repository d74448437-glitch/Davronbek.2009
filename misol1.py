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







# git init
# git add main.py
# git commit -m "hello world so'zini chiqardik"
# git status
# git log
# git checkout
# git add .
# git reset .
