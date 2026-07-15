import discord
from discord.ext import commands

import config
import database as db


class DCBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        super().__init__(
            command_prefix=config.COMMAND_PREFIX,
            intents=intents,
            help_command=None,
        )

    async def setup_hook(self):
        db.init_db()
        await self.load_extension("cogs.economy")
        await self.load_extension("cogs.shop")
        await self.load_extension("cogs.casino")
        await self.load_extension("cogs.admin")

        synced = await self.tree.sync()
        print(f"✅ {len(synced)} slash commands disync!")

    async def on_ready(self):
        print(f"🤖 Bot online sebagai {self.user} (ID: {self.user.id})")
        print(f"📡 Prefix: {config.COMMAND_PREFIX} | Slash: /")
        if config.ADMIN_IDS:
            print(f"🔧 Admin IDs: {config.ADMIN_IDS}")
        await self.change_presence(
            activity=discord.Game(name="/bantuan | Ekonomi & Casino")
        )


def main():
    if not config.DISCORD_TOKEN:
        print("❌ DISCORD_TOKEN tidak ditemukan!")
        print("Buat file .env dan isi DISCORD_TOKEN=token_bot_kamu")
        return

    bot = DCBot()
    bot.run(config.DISCORD_TOKEN)


if __name__ == "__main__":
    main()
