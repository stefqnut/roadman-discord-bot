import discord
from datetime import datetime

class Colors:
    DEFAULT = 0x5865F2  # Discord Blurple
    SUCCESS = 0x57F287  # Discord Green
    WARNING = 0xFEE75C  # Discord Yellow
    DANGER = 0xED4245   # Discord Red
    INFO = 0x3BA55D     # Info Green
    DARK = 0x2B2D31     # Sleek Dark

def create_embed(title: str, description: str, color: int = Colors.DEFAULT) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=color,
        timestamp=datetime.utcnow()
    )
    embed.set_footer(text="Roadman Bot • Discord Moderation & Utility")
    return embed

def create_success_embed(title: str, description: str) -> discord.Embed:
    return create_embed(f"✅ {title}", description, Colors.SUCCESS)

def create_danger_embed(title: str, description: str) -> discord.Embed:
    return create_embed(f"❌ {title}", description, Colors.DANGER)

def create_warn_embed(title: str, description: str) -> discord.Embed:
    return create_embed(f"⚠️ {title}", description, Colors.WARNING)

def create_info_embed(title: str, description: str) -> discord.Embed:
    return create_embed(f"ℹ️ {title}", description, Colors.DEFAULT)
