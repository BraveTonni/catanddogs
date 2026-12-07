import asyncio
import os
import uuid

from telethon import TelegramClient, events
from telethon.errors import SessionPasswordNeededError

from config import (
    MODEL_PATH,
    TEMP_DIR,
    TG_API_HASH,
    TG_API_ID,
    TG_PHONE,
    TG_SESSION_PATH,
    TG_TARGETS,
)
from detector import AnimalDetector, AnimalKind

detector = AnimalDetector(str(MODEL_PATH))


async def main():
    client = TelegramClient(str(TG_SESSION_PATH), TG_API_ID, TG_API_HASH, device_model="PC", system_version="Windows 10", app_version="4.16.4")

    await client.connect()

    if not await client.is_user_authorized():
        await client.send_code_request(TG_PHONE)
        code = input("Введите код из СМС: ")
        try:
            await client.sign_in(TG_PHONE, code)
        except SessionPasswordNeededError:
            pw = input("Введите 2FA пароль: ")
            await client.sign_in(password=pw)

    me = await client.get_me()
    chats = [await client.get_entity(t) for t in TG_TARGETS]

    msg = await client.send_message(chats[0], "model runned")
    for c in chats[1:]:
        await client.send_message(c, "model runned")

    @client.on(events.NewMessage)
    async def handler(event):
        if not event.is_private:
            return
        if not event.photo:
            return

        os.makedirs(TEMP_DIR, exist_ok=True)
        filename = os.path.join(TEMP_DIR, f"{uuid.uuid4().hex}.jpg")
        await event.download_media(filename)

        reply = await event.reply("One second... Detected...")

        result: AnimalKind = detector.detect(filename)
        await reply.edit(f"Success detected! {result.value}!")

        if os.path.exists(filename):
            os.remove(filename)

    print("Запущено. Ожидание фото...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
