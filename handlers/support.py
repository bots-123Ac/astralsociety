"""
handlers/support.py — /support command + support button callback.

Sends a professional message with a clickable link to the
Astral × Support bot.
"""

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, LinkPreviewOptions

from keyboards.main_menu import support_kb

router = Router()

SUPPORT_BOT_NAME = "˹𝐀𝐬𝐭𝐫𝐚𝐥 ꭙ 𝐒𝐮𝐩𝐩𝐨𝐫𝐭˼"

SUPPORT_TEXT = (
    "🛠 <b>Astral × Support</b>\n"
    "━━━━━━━━━━━━━━━━━━━━\n\n"
    "Got something to tell us? We're all ears! 👂\n\n"
    "Whether it's:\n"
    "💬 <b>Feedback</b> — tell us what you think\n"
    "⭐ <b>Compliment</b> — appreciate something you love\n"
    "💡 <b>Feature Suggestion</b> — share your ideas\n"
    "🔧 <b>Feature Improvement</b> — suggest changes to existing features\n"
    "🐛 <b>Bug Report</b> — report an error or issue\n\n"
    "You can directly contact our support bot.\n"
    "We read every single message. 💙\n\n"
    "👇 <b>Click below to reach us:</b>"
)


# ═══════════════════════════════════════════════
# /support — COMMAND
# ═══════════════════════════════════════════════
@router.message(Command("support"))
async def cmd_support(message: Message):
    await message.answer(
        SUPPORT_TEXT,
        reply_markup=support_kb(),
        link_preview_options=LinkPreviewOptions(is_disabled=True),
    )


# ═══════════════════════════════════════════════
# support:click — CALLBACK (if used from inline button)
# ═══════════════════════════════════════════════
@router.callback_query(F.data == "support:click")
async def cb_support(callback: CallbackQuery):
    await callback.message.answer(
        SUPPORT_TEXT,
        reply_markup=support_kb(),
        link_preview_options=LinkPreviewOptions(is_disabled=True),
    )
    await callback.answer()
