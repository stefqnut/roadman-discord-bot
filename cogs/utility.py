import discord
from discord.ext import commands
from discord import app_commands
import time
import platform
from utils.embeds import create_embed, create_info_embed, Colors

class Utility(commands.Cog):
    """Informational, latency, user dossiers and interactive help manifesto."""

    def __init__(self, bot):
        self.bot = bot

    # --- PING ---
    @commands.command(name="ping", aliases=["latency"])
    async def ping_prefix(self, ctx):
        """Check the bot latency and Discord API heartbeat."""
        start = time.perf_counter()
        msg = await ctx.send(embed=create_info_embed("Pinging...", "Connecting to Discord gateway..."))
        end = time.perf_counter()

        latency = round((end - start) * 1000)
        api_latency = round(self.bot.latency * 1000)

        embed = create_embed(
            "⚡ Bot Latency",
            f"**Roundtrip Message Delay:** `{latency}ms`\n**Discord WebSocket Ping:** `{api_latency}ms`",
            Colors.SUCCESS
        )
        await msg.edit(embed=embed)

    @app_commands.command(name="ping", description="Check the bot latency and API heartbeat.")
    async def ping_slash(self, interaction: discord.Interaction):
        api_latency = round(self.bot.latency * 1000)
        embed = create_embed(
            "⚡ Bot Latency",
            f"**Discord WebSocket Ping:** `{api_latency}ms`",
            Colors.SUCCESS
        )
        await interaction.response.send_message(embed=embed)

    # --- USERINFO ---
    @commands.command(name="userinfo", aliases=["whois", "profile"])
    async def userinfo_prefix(self, ctx, member: discord.Member = None):
        """Inspect a member's account information and server roles."""
        target = member or ctx.author
        roles = [r.name for r in target.roles if r.id != ctx.guild.id]
        role_str = ", ".join(roles) if roles else "No special roles"

        embed = create_embed(
            f"User Profile: {target}",
            f"**User ID:** `{target.id}`\n"
            f"**Created Account:** <t:{int(target.created_at.timestamp())}:F> (<t:{int(target.created_at.timestamp())}:R>)\n"
            f"**Joined Server:** <t:{int(target.joined_at.timestamp())}:F> (<t:{int(target.joined_at.timestamp())}:R>)\n"
            f"**Top Role:** {target.top_role.name}\n"
            f"**Roles ({len(roles)}):** {role_str}\n"
            f"**Bot Account:** {'Yes' if target.bot else 'No'}",
            Colors.DEFAULT
        )
        if target.display_avatar:
            embed.set_thumbnail(url=target.display_avatar.url)
        await ctx.send(embed=embed)

    @app_commands.command(name="userinfo", description="Inspect a member's account details and roles.")
    @app_commands.describe(member="Member to inspect (optional)")
    async def userinfo_slash(self, interaction: discord.Interaction, member: discord.Member = None):
        target = member or interaction.user
        roles = [r.name for r in target.roles if r.id != interaction.guild.id]
        role_str = ", ".join(roles) if roles else "No special roles"

        embed = create_embed(
            f"User Profile: {target}",
            f"**User ID:** `{target.id}`\n"
            f"**Created Account:** <t:{int(target.created_at.timestamp())}:F> (<t:{int(target.created_at.timestamp())}:R>)\n"
            f"**Joined Server:** <t:{int(target.joined_at.timestamp())}:F> (<t:{int(target.joined_at.timestamp())}:R>)\n"
            f"**Top Role:** {target.top_role.name}\n"
            f"**Roles ({len(roles)}):** {role_str}\n"
            f"**Bot Account:** {'Yes' if target.bot else 'No'}",
            Colors.DEFAULT
        )
        if target.display_avatar:
            embed.set_thumbnail(url=target.display_avatar.url)
        await interaction.response.send_message(embed=embed)

    # --- AVATAR ---
    @commands.command(name="avatar", aliases=["av", "pfp"])
    async def avatar_prefix(self, ctx, member: discord.Member = None):
        """Display a member's profile picture."""
        target = member or ctx.author
        embed = create_embed(f"Avatar: {target}", f"[Direct Avatar Link]({target.display_avatar.url})", Colors.DEFAULT)
        embed.set_image(url=target.display_avatar.url)
        await ctx.send(embed=embed)

    @app_commands.command(name="avatar", description="Display a member's profile avatar.")
    @app_commands.describe(member="Member whose avatar to view (optional)")
    async def avatar_slash(self, interaction: discord.Interaction, member: discord.Member = None):
        target = member or interaction.user
        embed = create_embed(f"Avatar: {target}", f"[Direct Avatar Link]({target.display_avatar.url})", Colors.DEFAULT)
        embed.set_image(url=target.display_avatar.url)
        await interaction.response.send_message(embed=embed)

    # --- SERVERINFO ---
    @commands.command(name="serverinfo", aliases=["guildinfo"])
    async def serverinfo_prefix(self, ctx):
        """View server statistics, owner, channels and boost tier."""
        g = ctx.guild
        embed = create_embed(
            f"Server Information: {g.name}",
            f"**Server ID:** `{g.id}`\n"
            f"**Server Owner:** {g.owner} (`{g.owner_id}`)\n"
            f"**Created On:** <t:{int(g.created_at.timestamp())}:F>\n"
            f"**Member Count:** `{g.member_count}`\n"
            f"**Text Channels:** `{len(g.text_channels)}` | **Voice:** `{len(g.voice_channels)}`\n"
            f"**Role Count:** `{len(g.roles)}`\n"
            f"**Boost Level:** Tier {g.premium_tier} ({g.premium_subscription_count} boosts)\n"
            f"**Verification Level:** {g.verification_level}",
            Colors.DEFAULT
        )
        if g.icon:
            embed.set_thumbnail(url=g.icon.url)
        await ctx.send(embed=embed)

    @app_commands.command(name="serverinfo", description="View server stats, owner, channels and boost level.")
    async def serverinfo_slash(self, interaction: discord.Interaction):
        g = interaction.guild
        embed = create_embed(
            f"Server Information: {g.name}",
            f"**Server ID:** `{g.id}`\n"
            f"**Server Owner:** {g.owner} (`{g.owner_id}`)\n"
            f"**Created On:** <t:{int(g.created_at.timestamp())}:F>\n"
            f"**Member Count:** `{g.member_count}`\n"
            f"**Text Channels:** `{len(g.text_channels)}` | **Voice:** `{len(g.voice_channels)}`\n"
            f"**Role Count:** `{len(g.roles)}`\n"
            f"**Boost Level:** Tier {g.premium_tier} ({g.premium_subscription_count} boosts)\n"
            f"**Verification Level:** {g.verification_level}",
            Colors.DEFAULT
        )
        if g.icon:
            embed.set_thumbnail(url=g.icon.url)
        await interaction.response.send_message(embed=embed)

    # --- BOTINFO ---
    @commands.command(name="botinfo", aliases=["stats"])
    async def botinfo_prefix(self, ctx):
        """View bot system information, versions and resource stats."""
        embed = create_embed(
            "Bot System Stats",
            f"**Bot Name:** Roadman Bot\n"
            f"**Framework:** discord.py v2.0\n"
            f"**Python Version:** {platform.python_version()}\n"
            f"**Guilds Connected:** `{len(self.bot.guilds)}`\n"
            f"**Total Users:** `{len(self.bot.users)}`\n"
            f"**Slash Commands:** Active (`tree.sync()`)",
            Colors.DEFAULT
        )
        await ctx.send(embed=embed)

    # --- HELP ---
    @commands.command(name="help")
    async def help_prefix(self, ctx):
        """Display the complete bot command list."""
        embed = create_embed(
            "Roadman Bot — Command Guide",
            "Prefix: `!roadman ` or `!rm ` | Slash commands: `/`\n\n"
            "🛡️ **MODERATION**\n"
            "• `ban <@user> [reason]` : Ban a user from the server.\n"
            "• `kick <@user> [reason]` : Kick a user from the server.\n"
            "• `timeout <@user> <mins>` : Timeout a member.\n"
            "• `untimeout <@user>` : Remove timeout from a member.\n"
            "• `warn <@user> [reason]` : Issue a warning strike.\n"
            "• `purge <1-100>` : Bulk delete messages.\n"
            "• `slowmode <secs>` : Set channel slowmode.\n"
            "• `lock` / `unlock` : Lock or unlock current channel.\n"
            "• `unban <userID> [reason]` : Unban a member.\n\n"
            "⚙️ **UTILITY**\n"
            "• `ping` : Check bot and gateway latency.\n"
            "• `userinfo [@user]` : User account info and roles.\n"
            "• `avatar [@user]` : View member's avatar.\n"
            "• `serverinfo` : Server statistics and boost level.\n"
            "• `botinfo` : Bot system version and connected guilds.\n\n"
            "🎲 **FUN**\n"
            "• `8ball <question>` : Ask a question to 8ball.\n"
            "• `coinflip` : Flip a coin (Heads/Tails).\n"
            "• `roll [sides]` : Roll a dice (default 6 sides).\n"
            "• `poll <question>` : Create a reaction voting poll.",
            Colors.DEFAULT
        )
        await ctx.send(embed=embed)

    @app_commands.command(name="help", description="Display the complete bot command list.")
    async def help_slash(self, interaction: discord.Interaction):
        embed = create_embed(
            "Roadman Bot — Command Guide",
            "Slash commands (`/`) are active across all modules:\n\n"
            "🛡️ **MODERATION:** `/ban`, `/kick`, `/timeout`, `/untimeout`, `/warn`, `/purge`, `/slowmode`, `/unban`\n"
            "⚙️ **UTILITY:** `/ping`, `/userinfo`, `/avatar`, `/serverinfo`, `/help`\n"
            "🎲 **FUN:** `/8ball`, `/coinflip`, `/roll`, `/poll`",
            Colors.DEFAULT
        )
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Utility(bot))
