import discord
from discord.ext import commands
from discord import app_commands
import random
from utils.embeds import create_embed, Colors

EIGHT_BALL_ANSWERS = [
    "It is certain.",
    "It is decidedly so.",
    "Without a doubt.",
    "Yes, definitely.",
    "You may rely on it.",
    "As I see it, yes.",
    "Most likely.",
    "Outlook good.",
    "Yes.",
    "Signs point to yes.",
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Cannot predict now.",
    "Concentrate and ask again.",
    "Don't count on it.",
    "My reply is no.",
    "My sources say no.",
    "Outlook not so good.",
    "Very doubtful."
]

class Fun(commands.Cog):
    """Entertainment, 8ball, coin toss, dice roll and polling."""

    def __init__(self, bot):
        self.bot = bot

    # --- 8BALL ---
    @commands.command(name="8ball", aliases=["oracle", "ask"])
    async def eightball_prefix(self, ctx, *, question: str):
        """Ask the magic 8ball a question."""
        ans = random.choice(EIGHT_BALL_ANSWERS)
        embed = create_embed(
            "🎱 Magic 8-Ball",
            f"**Question:** {question}\n**Answer:** {ans}",
            Colors.DEFAULT
        )
        await ctx.send(embed=embed)

    @app_commands.command(name="8ball", description="Ask the magic 8ball a question.")
    @app_commands.describe(question="The question you want to ask")
    async def eightball_slash(self, interaction: discord.Interaction, question: str):
        ans = random.choice(EIGHT_BALL_ANSWERS)
        embed = create_embed(
            "🎱 Magic 8-Ball",
            f"**Question:** {question}\n**Answer:** {ans}",
            Colors.DEFAULT
        )
        await interaction.response.send_message(embed=embed)

    # --- COINFLIP ---
    @commands.command(name="coinflip", aliases=["flip", "coin"])
    async def coinflip_prefix(self, ctx):
        """Flip a coin (Heads or Tails)."""
        outcome = "🪙 Heads" if random.random() > 0.5 else "🪙 Tails"
        embed = create_embed("Coin Flip", f"The coin landed on: **{outcome}**", Colors.DEFAULT)
        await ctx.send(embed=embed)

    @app_commands.command(name="coinflip", description="Flip a coin (Heads or Tails).")
    async def coinflip_slash(self, interaction: discord.Interaction):
        outcome = "🪙 Heads" if random.random() > 0.5 else "🪙 Tails"
        embed = create_embed("Coin Flip", f"The coin landed on: **{outcome}**", Colors.DEFAULT)
        await interaction.response.send_message(embed=embed)

    # --- ROLL / DICE ---
    @commands.command(name="roll", aliases=["dice"])
    async def roll_prefix(self, ctx, sides: int = 6):
        """Roll a dice with specified sides (default: 6)."""
        if sides < 2 or sides > 1000:
            sides = 6
        result = random.randint(1, sides)
        embed = create_embed("Dice Roll 🎲", f"You rolled a **{result}** (1 - {sides})", Colors.DEFAULT)
        await ctx.send(embed=embed)

    @app_commands.command(name="roll", description="Roll a dice with specified sides (default: 6).")
    @app_commands.describe(sides="Number of sides on the dice (default: 6)")
    async def roll_slash(self, interaction: discord.Interaction, sides: int = 6):
        if sides < 2 or sides > 1000:
            sides = 6
        result = random.randint(1, sides)
        embed = create_embed("Dice Roll 🎲", f"You rolled a **{result}** (1 - {sides})", Colors.DEFAULT)
        await interaction.response.send_message(embed=embed)

    # --- POLL ---
    @commands.command(name="poll")
    @commands.has_permissions(manage_messages=True)
    async def poll_prefix(self, ctx, *, question: str):
        """Create a quick yes/no reaction poll."""
        embed = create_embed("📊 Community Poll", f"**{question}**\n\nReact below to cast your vote!", Colors.DEFAULT)
        embed.set_footer(text=f"Poll created by {ctx.author.display_name}")
        msg = await ctx.send(embed=embed)
        await msg.add_reaction("👍")
        await msg.add_reaction("👎")

    @app_commands.command(name="poll", description="Create a community poll.")
    @app_commands.describe(question="The question to put up for voting")
    @app_commands.default_permissions(manage_messages=True)
    async def poll_slash(self, interaction: discord.Interaction, question: str):
        embed = create_embed("📊 Community Poll", f"**{question}**\n\nReact below to cast your vote!", Colors.DEFAULT)
        embed.set_footer(text=f"Poll created by {interaction.user.display_name}")
        await interaction.response.send_message(embed=embed)
        msg = await interaction.original_response()
        await msg.add_reaction("👍")
        await msg.add_reaction("👎")

async def setup(bot):
    await bot.add_cog(Fun(bot))
