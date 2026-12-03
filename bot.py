ices(gifts, weights=weights, k=1)[0]
return chosen
====================== КЛАВИАТУРЫ ======================
def main_keyboard():
kb = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text=CASES["starter"]["name"], callback_data="case:starter")],
[InlineKeyboardButton(text=CASES["winter"]["name"], callback_data="case:winter")],
[InlineKeyboardButton(text=CASES["neon"]["name"], callback_data="case:neon")],
[InlineKeyboardButton(text=CASES["royal"]["name"], callback_data="case:royal")],
[InlineKeyboardButton(text="🎒 Мой инвентарь", callback_data="inventory")]
])
return kb
====================== БОТ ======================
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

@dp.message(Command("start"))
async def cmd_start(message: Message):
opens = get_opens(message.from_user.id)
remaining = MAX_OPENS - opens
text = (
f"Привет! 🎁\n\n"
f"Здесь можно бесплатно открывать кейсы с NFT-подарками.\n"
f"Лимит: {MAX_OPENS} открытий.\n"
f"Осталось открытий: <b>{remaining}</b>\n\n"
f"Выбирай кейс:"
)
await message.answer(text, reply_markup=main_keyboard(), parse_mode="HTML")

@dp.callback_query(F.data.startswith("case:"))
async def open_case_handler(callback: CallbackQuery):
user_id = callback.from_user.id
opens = get_opens(user_id)
if opens >= MAX_OPENS:
    await callback.answer("Лимит открытий исчерпан (10/10) 😢", show_alert=True)
    return

case_key = callback.data.split(":")[1]
case = CASES[case_key]
gift = open_case(case_key)

add_open(user_id)
add_to_inventory(user_id, gift["name"], gift["rarity"], case["name"])

remaining = MAX_OPENS - (opens + 1)
rarity_emoji = RARITY_EMOJI.get(gift["rarity"], "⚪")

text = (
    f"🎉 Ты открыл <b>{case['name']}</b>!\n\n"
    f"{gift['emoji']} <b>{gift['name']}</b>\n"
    f"{rarity_emoji} Редкость: <b>{gift['rarity']}</b>\n\n"
    f"Осталось открытий: <b>{remaining}</b>"
)

await callback.message.edit_text(text, reply_markup=main_keyboard(), parse_mode="HTML")
await callback.answer()
@dp.callback_query(F.data == "inventory")
async def inventory_handler(callback: CallbackQuery):
items = get_inventory(callback.from_user.id)
if not items:
    text = "🎒 Твой инвентарь пуст.\nОткрой хотя бы один кейс!"
else:
    text = "🎒 <b>Твой инвентарь:</b>\n\n"
    for gift_name, rarity, case_name, opened_at in items[:30]:  # последние 30
        emoji = RARITY_EMOJI.get(rarity, "⚪")
        text += f"{emoji} <b>{gift_name}</b> ({rarity})\n└ из {case_name} • {opened_at}\n\n"

await callback.message.edit_text(text, reply_markup=main_keyboard(), parse_mode="HTML")
await callback.answer()
====================== ЗАПУСК ======================
async def main():
init_db()
print("Бот запущен...")
await dp.start_polling(bot)

if name == "main":
asyncio.run(main())