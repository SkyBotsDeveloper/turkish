from pyrogram import filters
from VIVAANXMUSIC import app

# Dice 🎲
@app.on_message(filters.command("dice"))
async def roll_dice(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "🎲")
        m = x.dice.value
        await message.reply_text(f"🎲 Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")

# Dart 🎯
@app.on_message(filters.command("dart"))
async def throw_dart(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "🎯")
        m = x.dice.value
        await message.reply_text(f"🎯 Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")

# Basketball 🏀
@app.on_message(filters.command("basket"))
async def shoot_basket(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "🏀")
        m = x.dice.value
        await message.reply_text(f"🏀 Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")

# Jackpot 🎰
@app.on_message(filters.command("jackpot"))
async def spin_jackpot(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "🎰")
        m = x.dice.value
        await message.reply_text(f"🎰 Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")

# Bowling Ball 🎳
@app.on_message(filters.command("ball"))
async def roll_ball(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "🎳")
        m = x.dice.value
        await message.reply_text(f"🎳 Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")

# Football ⚽
@app.on_message(filters.command("football"))
async def kick_football(bot, message):
    try:
        x = await bot.send_dice(message.chat.id, "⚽")
        m = x.dice.value
        await message.reply_text(f"⚽ Selam {message.from_user.mention}, skorun: {m}", quote=True)
    except Exception as e:
        await message.reply_text(f"❌ Hata: {str(e)}")


