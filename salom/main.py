import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from yt_dlp import YoutubeDL

# Bot tokeningizni yozing
TOKEN = "8483932003:AAFDoA72Z9OtCfhwZRn5VJT4Y-bFYYEVS5I"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Video yuklash funksiyasi
def download_video(url):
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.mp4',
        'quiet': True,
    }
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

@dp.message(F.text.contains("instagram.com/reels/") | F.text.contains("instagram.com/reel/"))
async def handle_reels(message: types.Message):
    wait_msg = await message.answer("Video tayyorlanmoqda, iltimos kutib turing... ⏳")
    
    try:
        url = message.text
        # Videoni yuklab olish (bloklamaslik uchun asinxron emas, oddiy chaqiramiz)
        download_video(url)
        
        # Videoni Telegramga yuborish
        video = types.FSInputFile("video.mp4")
        await message.answer_video(video, caption="Mana siz so'ragan video! ✅")
        
        # Faylni o'chirib tashlash (joy egallamasligi uchun)
        os.remove("video.mp4")
        await wait_msg.delete()
        
    except Exception as e:
        await wait_msg.edit_text("Xatolik yuz berdi! Link noto'g'ri yoki video yopiq profilda bo'lishi mumkin. ❌")
        print(f"Xato: {e}")

@dp.message()
async def start_cmd(message: types.Message):
    await message.answer("Menga Instagram Reels linkini yuboring, men uni yuklab beraman! 📥")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())