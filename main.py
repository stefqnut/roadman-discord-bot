import asyncio
import os
import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv
from utils.embeds import create_danger_embed

load_dotenv()

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.bans = True
intents.messages = True
intents.message_content = True

def get_prefix(bot, message):
    return ["!roadman ", "!rm ", "!roadman", "!rm"]

class RoadmanBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=get_prefix,
            intents=intents,
            help_command=None,
            case_insensitive=True
        )
        self.status_index = 0
        self.statuses = [
            ("over the server 🛡️ | !roadman help", discord.ActivityType.watching),
            ("Slash commands /ban /help", discord.ActivityType.playing),
            ("discord.py v2.0 Moderation", discord.ActivityType.competing)
        ]

    async def setup_hook(self):
        # Load all core cogs
        cogs = ["cogs.moderation", "cogs.fun", "cogs.utility"]
        for cog in cogs:
            try:
                await self.load_extension(cog)
                print(f"[COG LOADED] {cog}")
            except Exception as e:
                print(f"[COG ERROR] Failed to load {cog}: {e}")

        # Sync application slash commands
        guild_id = os.getenv("GUILD_ID")
        if guild_id:
            guild_obj = discord.Object(id=int(guild_id))
            self.tree.copy_global_to(guild=guild_obj)
            await self.tree.sync(guild=guild_obj)
            print(f"✅ Synced application slash commands to guild: {guild_id}")
        else:
            await self.tree.sync()
            print("✅ Synced application slash commands globally!")

    async def on_ready(self):
        print("=" * 50)
        print(f"Roadman Bot v2.0 (discord.py) is online!")
        print(f"Logged in as: {self.user} (ID: {self.user.id})")
        print(f"Guilds: {len(self.guilds)} | Users: {len(self.users)}")
        print("=" * 50)
        if not self.rotate_presence.is_running():
            self.rotate_presence.start()

    @tasks.loop(seconds=20)
    async def rotate_presence(self):
        name, act_type = self.statuses[self.status_index]
        await self.change_presence(activity=discord.Activity(name=name, type=act_type))
        self.status_index = (self.status_index + 1) % len(self.statuses)

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandNotFound):
            return
        elif isinstance(error, commands.MissingPermissions):
            await ctx.send(embed=create_danger_embed("Permission Denied", "You do not have the required permissions for this command!"))
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(embed=create_danger_embed("Missing Argument", f"Missing argument: `{error.param.name}`. Use `!roadman help` for guidance."))
        else:
            print(f"[ERROR] {error}")
            await ctx.send(embed=create_danger_embed("Command Error", "An error occurred while executing this command."))

bot = RoadmanBot()

if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN")
    if not token or token == "your_bot_token_here":
        print("\n⚠️ No valid DISCORD_TOKEN found in .env")
        print("👉 Create a bot application at https://discord.com/developers/applications and paste your token in .env")
        print("👉 Then run: python3 main.py\n")
    else:
        bot.run(token)
