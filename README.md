# 🤖 Roadman Discord Bot (discord.py 2022 Edition)

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Discord.py v2.0](https://img.shields.io/badge/discord.py-v2.0-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discordpy.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-57F287?style=for-the-badge)](https://github.com/stefannut/roadman)

> Powerful, clean and modern Discord moderation & utility bot built with **Python 3 and discord.py v2.0**.

---

## 🌟 Features

- 🛡️ **Comprehensive Moderation Suite**: Full set of moderation tools including ban, kick, timeout/mute, untimeout, warning strikes tracker, message purger, slowmode, channel lock and unlock.
- ⚡ **Dual Command Interface**: Native support for **Discord Application Slash Commands (`/`)** and **Classic Prefix Commands (`!roadman <cmd>` / `!rm <cmd>`)**.
- 📊 **Informational & Utility Tools**: Latency ping, detailed user profiles (`userinfo`), avatar fetcher, guild statistics (`serverinfo`), and bot system health stats.
- 🎲 **Interactive Entertainment**: Magic 8-Ball, coin toss, customizable dice roller, and community reaction polls.
- 🎨 **Modern Discord Embeds**: Consistent, aesthetic Discord blurple/colored embeds across all bot responses.
- 🧩 **Modular Cog Architecture**: Organized by category with independent cogs and asynchronous loading.

---

## 📜 Command List

### 🛡️ Moderation Commands

| Command | Slash Command | Description | Permission |
| :--- | :--- | :--- | :--- |
| `!roadman ban <@user> [reason]` | `/ban member reason [delete_days]` | Ban a user from the server | `Ban Members` |
| `!roadman kick <@user> [reason]` | `/kick member reason` | Kick a user from the server | `Kick Members` |
| `!roadman timeout <@user> <mins>` | `/timeout member minutes [reason]` | Timeout/mute a member (1-40320m) | `Moderate Members` |
| `!roadman untimeout <@user>` | `/untimeout member [reason]` | Remove timeout from a member | `Moderate Members` |
| `!roadman warn <@user> [reason]` | `/warn member reason` | Issue an official strike/warning | `Manage Messages` |
| `!roadman purge <1-100>` | `/purge amount` | Bulk delete messages from channel | `Manage Messages` |
| `!roadman slowmode <seconds>` | `/slowmode seconds` | Set channel slowmode delay (0-21600s) | `Manage Channels` |
| `!roadman lock` / `!roadman unlock` | *(prefix)* | Lock or unlock current channel | `Manage Channels` |
| `!roadman unban <userID> [reason]` | `/unban user_id [reason]` | Unban a member by their user ID | `Ban Members` |

### ⚙️ Utility & Information

| Command | Slash Command | Description |
| :--- | :--- | :--- |
| `!roadman ping` | `/ping` | Check roundtrip latency and gateway heartbeat |
| `!roadman userinfo [@user]` | `/userinfo [member]` | View user profile, join dates and roles |
| `!roadman avatar [@user]` | `/avatar [member]` | View and get direct link to member avatar |
| `!roadman serverinfo` | `/serverinfo` | View server statistics, channels and boost tier |
| `!roadman botinfo` | *(prefix)* | System information and connected guilds count |
| `!roadman help` | `/help` | Interactive command guide and documentation |

### 🎲 Fun & Games

| Command | Slash Command | Description |
| :--- | :--- | :--- |
| `!roadman 8ball <question>` | `/8ball question` | Ask the Magic 8-Ball a question |
| `!roadman coinflip` | `/coinflip` | Flip a coin (Heads or Tails) |
| `!roadman roll [sides]` | `/roll [sides]` | Roll a dice (default: 6 sides) |
| `!roadman poll <question>` | `/poll question` | Create a reaction poll with thumbs up/down |

---

## 📁 Project Structure

```
roadman/
├── .env.example                # Sample environment variables
├── .gitignore                  # Git ignore rules for virtualenvs and secrets
├── LICENSE                     # MIT License (2022)
├── requirements.txt            # Python dependencies (discord.py, python-dotenv)
├── README.md                   # Complete bot documentation
├── main.py                     # Bot client, cog loader & slash command sync
├── cogs/
│   ├── moderation.py           # Ban, kick, timeout, warn, purge, slowmode, unban
│   ├── utility.py              # Ping, userinfo, avatar, serverinfo, botinfo, help
│   └── fun.py                  # 8ball, coinflip, roll, poll
└── utils/
    └── embeds.py               # Custom Discord embed helpers and color tokens
```

---

## 🚀 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/stefannut/roadman.git
cd roadman
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
```
Edit `.env` and set your token:
```env
DISCORD_TOKEN=your_bot_token_here
GUILD_ID=your_development_guild_id_here
PREFIX=!roadman 
```

### 5. Run Roadman Bot
```bash
python3 main.py
```

---

## 📅 Commit History & Timeline (2022)

- `13.01.2022`: Initial project scaffold, requirements.txt, and license.
- `18.01.2022`: Core bot client setup, presence rotator, and embed color palette.
- `26.01.2022`: Moderation cog with ban, kick, and unban commands.
- `04.02.2022`: Timeout, warning strike tracker, and message purger.
- `14.02.2022`: Slowmode, channel lock and unlock utilities.
- `23.02.2022`: Fun module with 8ball, coinflip, dice roll, and reaction poll.
- `01.03.2022`: Userinfo, avatar inspection, serverinfo, and `discord.py v2.0` app_commands sync.
- `08.03.2022`: Complete documentation, command guide, and v2.0 stable release.

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

<!-- update: 2023 maintenance -->
