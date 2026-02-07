import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

# Emoji → Role mapping
roles = {
    os.getenv("EMOJI1"): int(os.getenv("ROLE1")),
    os.getenv("EMOJI2"): int(os.getenv("ROLE2")),
    os.getenv("EMOJI3"): int(os.getenv("ROLE3")),
    os.getenv("EMOJI4"): int(os.getenv("ROLE4")),
    os.getenv("EMOJI5"): int(os.getenv("ROLE5")),
}

intents = discord.Intents.default()
intents.members = True
intents.reactions = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# Command to send embed
@bot.command()
async def sendroles(ctx):
    if not ctx.author.guild_permissions.administrator:
        return

    embed = discord.Embed(
        title="Server Notification Roles",
        description=(
            "React below to receive pings:\n\n"
            f"{list(roles.keys())[0]} Node Ping\n"
            f"{list(roles.keys())[1]} Announcements\n"
            f"{list(roles.keys())[2]} Support Ping\n"
            f"{list(roles.keys())[3]} Downtime Ping\n"
            f"{list(roles.keys())[4]} Uptime Ping"
        ),
        color=0x9B59B6  # Purple
    )

    channel = bot.get_channel(CHANNEL_ID)
    msg = await channel.send(embed=embed)

    # Add reactions
    for emoji in roles:
        await msg.add_reaction(emoji)

# Add Role on Reaction
@bot.event
async def on_raw_reaction_add(payload):
    if payload.user_id == bot.user.id:
        return

    emoji = str(payload.emoji)
    if emoji not in roles:
        return

    guild = bot.get_guild(GUILD_ID)
    member = guild.get_member(payload.user_id)
    role = guild.get_role(roles[emoji])

    if member and role:
        await member.add_roles(role)

# Remove Role on Reaction Remove
@bot.event
async def on_raw_reaction_remove(payload):
    emoji = str(payload.emoji)
    if emoji not in roles:
        return

    guild = bot.get_guild(GUILD_ID)
    member = guild.get_member(payload.user_id)
    role = guild.get_role(roles[emoji])

    if member and role:
        await member.remove_roles(role)

bot.run(TOKEN)
