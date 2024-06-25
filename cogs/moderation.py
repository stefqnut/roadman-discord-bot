import discord
from discord.ext import commands
from discord import app_commands
import datetime
from utils.embeds import create_danger_embed, create_success_embed, create_warn_embed, create_info_embed

class Moderation(commands.Cog):
    """Complete Discord moderation suite with slash and prefix support."""

    def __init__(self, bot):
        self.bot = bot
        self.warns = {}  # {guild_id_user_id: [reasons]}

    # --- BAN ---
    @commands.command(name="ban")
    @commands.has_permissions(ban_members=True)
    async def ban_prefix(self, ctx, member: discord.Member, *, reason: str = "No reason provided."):
        """Ban a member from the server."""
        if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
            return await ctx.send(embed=create_danger_embed("Permission Error", "You cannot ban a member with a role equal to or higher than yours!"))

        if not member.guild_permissions.administrator and member.top_role >= ctx.guild.me.top_role:
            return await ctx.send(embed=create_danger_embed("Hierarchy Error", "The bot role is lower than this member's top role."))

        try:
            await member.send(embed=create_danger_embed(
                "Banned",
                f"You have been banned from **{ctx.guild.name}**.\n**Reason:** {reason}"
            ))
        except Exception:
            pass

        await member.ban(reason=f"[{ctx.author}] {reason}")
        await ctx.send(embed=create_success_embed(
            "Member Banned",
            f"**User:** {member} (`{member.id}`)\n**Moderator:** {ctx.author}\n**Reason:** {reason}"
        ))

    @app_commands.command(name="ban", description="Ban a member from the server.")
    @app_commands.describe(member="Member to ban", reason="Reason for the ban", delete_message_days="Number of days of messages to delete (0-7)")
    @app_commands.default_permissions(ban_members=True)
    async def ban_slash(self, interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided.", delete_message_days: int = 0):
        if member.top_role >= interaction.user.top_role and interaction.user != interaction.guild.owner:
            return await interaction.response.send_message(
                embed=create_danger_embed("Permission Error", "You cannot ban a member with a role equal or higher than yours!"),
                ephemeral=True
            )

        await interaction.response.defer()
        try:
            await member.send(embed=create_danger_embed(
                "Banned",
                f"You have been banned from **{interaction.guild.name}**.\n**Reason:** {reason}"
            ))
        except Exception:
            pass

        await member.ban(delete_message_days=delete_message_days, reason=f"[{interaction.user}] {reason}")
        await interaction.followup.send(embed=create_success_embed(
            "Member Banned",
            f"**User:** {member} (`{member.id}`)\n**Moderator:** {interaction.user}\n**Reason:** {reason}"
        ))

    # --- KICK ---
    @commands.command(name="kick")
    @commands.has_permissions(kick_members=True)
    async def kick_prefix(self, ctx, member: discord.Member, *, reason: str = "No reason provided."):
        """Kick a member from the server."""
        if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
            return await ctx.send(embed=create_danger_embed("Permission Error", "You cannot kick a member with equal or higher role!"))

        try:
            await member.send(embed=create_danger_embed(
                "Kicked",
                f"You have been kicked from **{ctx.guild.name}**.\n**Reason:** {reason}"
            ))
        except Exception:
            pass

        await member.kick(reason=f"[{ctx.author}] {reason}")
        await ctx.send(embed=create_success_embed(
            "Member Kicked",
            f"**User:** {member} (`{member.id}`)\n**Moderator:** {ctx.author}\n**Reason:** {reason}"
        ))

    @app_commands.command(name="kick", description="Kick a member from the server.")
    @app_commands.describe(member="Member to kick", reason="Reason for the kick")
    @app_commands.default_permissions(kick_members=True)
    async def kick_slash(self, interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided."):
        if member.top_role >= interaction.user.top_role and interaction.user != interaction.guild.owner:
            return await interaction.response.send_message(
                embed=create_danger_embed("Permission Error", "You cannot kick a member with equal or higher role!"),
                ephemeral=True
            )

        await interaction.response.defer()
        try:
            await member.send(embed=create_danger_embed(
                "Kicked",
                f"You have been kicked from **{interaction.guild.name}**.\n**Reason:** {reason}"
            ))
        except Exception:
            pass

        await member.kick(reason=f"[{interaction.user}] {reason}")
        await interaction.followup.send(embed=create_success_embed(
            "Member Kicked",
            f"**User:** {member} (`{member.id}`)\n**Moderator:** {interaction.user}\n**Reason:** {reason}"
        ))

    # --- TIMEOUT / MUTE ---
    @commands.command(name="timeout", aliases=["mute"])
    @commands.has_permissions(moderate_members=True)
    async def timeout_prefix(self, ctx, member: discord.Member, minutes: int, *, reason: str = "No reason provided."):
        """Place a member in timeout for a specified duration in minutes."""
        if minutes <= 0 or minutes > 40320:
            return await ctx.send(embed=create_warn_embed("Invalid Duration", "Duration must be between 1 and 40320 minutes (28 days)."))

        duration = datetime.timedelta(minutes=minutes)
        await member.timeout(duration, reason=f"[{ctx.author}] {reason}")

        await ctx.send(embed=create_success_embed(
            "Member Timed Out",
            f"**User:** {member}\n**Duration:** {minutes} minute(s)\n**Moderator:** {ctx.author}\n**Reason:** {reason}"
        ))

    @app_commands.command(name="timeout", description="Place a member in timeout for a given duration.")
    @app_commands.describe(member="Member to timeout", minutes="Duration in minutes (1 - 40320)", reason="Reason for timeout")
    @app_commands.default_permissions(moderate_members=True)
    async def timeout_slash(self, interaction: discord.Interaction, member: discord.Member, minutes: int, reason: str = "No reason provided."):
        if minutes <= 0 or minutes > 40320:
            return await interaction.response.send_message(
                embed=create_warn_embed("Invalid Duration", "Duration must be between 1 and 40320 minutes!"),
                ephemeral=True
            )

        duration = datetime.timedelta(minutes=minutes)
        await member.timeout(duration, reason=f"[{interaction.user}] {reason}")

        await interaction.response.send_message(embed=create_success_embed(
            "Member Timed Out",
            f"**User:** {member}\n**Duration:** {minutes} minute(s)\n**Moderator:** {interaction.user}\n**Reason:** {reason}"
        ))

    # --- UNTIMEOUT ---
    @commands.command(name="untimeout", aliases=["unmute"])
    @commands.has_permissions(moderate_members=True)
    async def untimeout_prefix(self, ctx, member: discord.Member, *, reason: str = "Timeout removed."):
        """Remove timeout from a member."""
        await member.timeout(None, reason=f"[{ctx.author}] {reason}")
        await ctx.send(embed=create_success_embed("Timeout Removed", f"Successfully removed timeout from {member}."))

    @app_commands.command(name="untimeout", description="Remove timeout from a member.")
    @app_commands.describe(member="Member to remove timeout from", reason="Reason for removing timeout")
    @app_commands.default_permissions(moderate_members=True)
    async def untimeout_slash(self, interaction: discord.Interaction, member: discord.Member, reason: str = "Timeout removed."):
        await member.timeout(None, reason=f"[{interaction.user}] {reason}")
        await interaction.response.send_message(embed=create_success_embed("Timeout Removed", f"Successfully removed timeout from {member}."))

    # --- WARN SYSTEM ---
    @commands.command(name="warn")
    @commands.has_permissions(manage_messages=True)
    async def warn_prefix(self, ctx, member: discord.Member, *, reason: str = "No reason provided."):
        """Issue a warning to a member."""
        key = f"{ctx.guild.id}_{member.id}"
        if key not in self.warns:
            self.warns[key] = []
        self.warns[key].append({"moderator": str(ctx.author), "reason": reason, "time": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M")})

        try:
            await member.send(embed=create_warn_embed(
                "Warning Received",
                f"You have been warned in **{ctx.guild.name}**.\n**Reason:** {reason}\n**Total Warnings:** {len(self.warns[key])}"
            ))
        except Exception:
            pass

        await ctx.send(embed=create_warn_embed(
            "Member Warned",
            f"**User:** {member}\n**Moderator:** {ctx.author}\n**Reason:** {reason}\n**Total Warnings:** {len(self.warns[key])}"
        ))

    @app_commands.command(name="warn", description="Issue a warning to a member.")
    @app_commands.describe(member="Member to warn", reason="Reason for warning")
    @app_commands.default_permissions(manage_messages=True)
    async def warn_slash(self, interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided."):
        key = f"{interaction.guild.id}_{member.id}"
        if key not in self.warns:
            self.warns[key] = []
        self.warns[key].append({"moderator": str(interaction.user), "reason": reason, "time": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M")})

        try:
            await member.send(embed=create_warn_embed(
                "Warning Received",
                f"You have been warned in **{interaction.guild.name}**.\n**Reason:** {reason}\n**Total Warnings:** {len(self.warns[key])}"
            ))
        except Exception:
            pass

        await interaction.response.send_message(embed=create_warn_embed(
            "Member Warned",
            f"**User:** {member}\n**Moderator:** {interaction.user}\n**Reason:** {reason}\n**Total Warnings:** {len(self.warns[key])}"
        ))

    # --- PURGE ---
    @commands.command(name="purge", aliases=["clear"])
    @commands.has_permissions(manage_messages=True)
    async def purge_prefix(self, ctx, amount: int):
        """Purge a specified number of messages."""
        if amount < 1 or amount > 100:
            return await ctx.send(embed=create_warn_embed("Invalid Amount", "Specify a number between 1 and 100 messages."))

        await ctx.message.delete()
        deleted = await ctx.channel.purge(limit=amount)
        msg = await ctx.send(embed=create_success_embed("Messages Cleared", f"Successfully deleted **{len(deleted)}** messages."))
        await msg.delete(delay=4)

    @app_commands.command(name="purge", description="Purge messages from the current channel (1-100).")
    @app_commands.describe(amount="Number of messages to delete (1-100)")
    @app_commands.default_permissions(manage_messages=True)
    async def purge_slash(self, interaction: discord.Interaction, amount: int):
        if amount < 1 or amount > 100:
            return await interaction.response.send_message(embed=create_warn_embed("Invalid Amount", "Specify between 1 and 100!"), ephemeral=True)

        deleted = await interaction.channel.purge(limit=amount)
        await interaction.response.send_message(embed=create_success_embed("Messages Cleared", f"Successfully deleted **{len(deleted)}** messages."))

    # --- SLOWMODE ---
    @commands.command(name="slowmode")
    @commands.has_permissions(manage_channels=True)
    async def slowmode_prefix(self, ctx, seconds: int):
        """Set slowmode delay for the channel in seconds (0 to disable)."""
        if seconds < 0 or seconds > 21600:
            return await ctx.send(embed=create_warn_embed("Invalid Time", "Slowmode must be between 0 and 21600 seconds (6 hours)."))

        await ctx.channel.edit(slowmode_delay=seconds)
        if seconds == 0:
            await ctx.send(embed=create_success_embed("Slowmode Disabled", "Channel slowmode has been turned off."))
        else:
            await ctx.send(embed=create_success_embed("Slowmode Set", f"Channel slowmode set to **{seconds}** second(s)."))

    @app_commands.command(name="slowmode", description="Set channel slowmode in seconds.")
    @app_commands.describe(seconds="Slowmode duration in seconds (0 to disable)")
    @app_commands.default_permissions(manage_channels=True)
    async def slowmode_slash(self, interaction: discord.Interaction, seconds: int):
        if seconds < 0 or seconds > 21600:
            return await interaction.response.send_message(embed=create_warn_embed("Invalid Time", "Slowmode must be between 0 and 21600 seconds!"), ephemeral=True)

        await interaction.channel.edit(slowmode_delay=seconds)
        if seconds == 0:
            await interaction.response.send_message(embed=create_success_embed("Slowmode Disabled", "Channel slowmode has been turned off."))
        else:
            await interaction.response.send_message(embed=create_success_embed("Slowmode Set", f"Channel slowmode set to **{seconds}** second(s)."))

    # --- LOCK & UNLOCK ---
    @commands.command(name="lock")
    @commands.has_permissions(manage_channels=True)
    async def lock_prefix(self, ctx):
        """Lock the current channel for @everyone."""
        await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
        await ctx.send(embed=create_warn_embed("Channel Locked 🔒", "This channel has been locked by a moderator."))

    @commands.command(name="unlock")
    @commands.has_permissions(manage_channels=True)
    async def unlock_prefix(self, ctx):
        """Unlock the current channel for @everyone."""
        await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
        await ctx.send(embed=create_success_embed("Channel Unlocked 🔓", "This channel is now open for messages."))

    # --- UNBAN ---
    @commands.command(name="unban")
    @commands.has_permissions(ban_members=True)
    async def unban_prefix(self, ctx, user_id: int, *, reason: str = "Unbanned by moderator."):
        """Unban a user by their user ID."""
        try:
            user = await self.bot.fetch_user(user_id)
            await ctx.guild.unban(user, reason=f"[{ctx.author}] {reason}")
            await ctx.send(embed=create_success_embed("User Unbanned", f"Successfully unbanned {user} (`{user_id}`)."))
        except Exception:
            await ctx.send(embed=create_danger_embed("Error", f"Could not unban ID `{user_id}`. Verify they were banned!"))

    @app_commands.command(name="unban", description="Unban a user by their user ID.")
    @app_commands.describe(user_id="Discord user ID to unban", reason="Reason for unbanning")
    @app_commands.default_permissions(ban_members=True)
    async def unban_slash(self, interaction: discord.Interaction, user_id: str, reason: str = "Unbanned by moderator."):
        try:
            uid = int(user_id)
            user = await self.bot.fetch_user(uid)
            await interaction.guild.unban(user, reason=f"[{interaction.user}] {reason}")
            await interaction.response.send_message(embed=create_success_embed("User Unbanned", f"Successfully unbanned {user} (`{user_id}`)."))
        except Exception:
            await interaction.response.send_message(embed=create_danger_embed("Error", "Could not unban this user ID."), ephemeral=True)

async def setup(bot):
    await bot.add_cog(Moderation(bot))

<!-- update: 2024 maintenance -->
