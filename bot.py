import discord
from discord.ext import commands

TOKEN = "YOUR_BOT_TOKEN"
VERIFY_CHANNEL_ID = 1431218011045499001
ROLE_ID = 1431217278778609715

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot logged in as {bot.user}")

@bot.event
async def on_message(message):
    # Anti-nuke basics
    if message.author.bot:
        return

    if message.channel.id != VERIFY_CHANNEL_ID:
        return

    if not message.attachments:
        return

    attachment = message.attachments[0]

    # Allow images only
    if not attachment.content_type or not attachment.content_type.startswith("image"):
        return

    guild = message.guild
    role = guild.get_role(ROLE_ID)
    member = message.author

    # One-time only
    if role in member.roles:
        await message.delete()
        return

    try:
        # Give role
        await member.add_roles(role, reason="YouTube subscribe proof")

        # DM confirmation
        try:
            await member.send("❤️ **THANKS TO SUBSCRIBE!**\nYou have received the Subscriber role.")
        except:
            pass

        # Channel confirmation
        await message.channel.send(
            f"✅ {member.mention} Subscribed confirmed! Role given.",
            delete_after=5
        )

        # Auto delete screenshot
        await message.delete()

    except Exception as e:
        print("Error:", e)

    await bot.process_commands(message)

bot.run(TOKEN)
