import discord
import asyncio
import datetime

TOKEN = "MTUyMjc3NzIxNjk3MzI3OTIzMg.G-V-Uw.SNUn0qkZE7d94aopliRw3F23BhsDhgZuvVA3l4"
CHANNEL_ID = 1522684484070412469  # replace with your channel ID

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def get_weekly_key():
    today = datetime.datetime.now()
    day_of_year = int(today.strftime("%j"))
    week_number = (day_of_year - 1) // 7 + 1
    return f"KEY-{today.year}-{week_number}"

# ---------------------------------------------------------
# AUTO SEND EVERY MONDAY AT 12:00 PM
# ---------------------------------------------------------
async def monday_key_task():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)

    while not client.is_closed():
        now = datetime.datetime.now()

        # Calculate next Monday
        days_until_monday = (7 - now.weekday()) % 7
        next_monday = now + datetime.timedelta(days=days_until_monday)

        # Set time to 12:00 PM
        target_time = next_monday.replace(hour=12, minute=0, second=0, microsecond=0)

        # Calculate wait time
        wait_seconds = (target_time - now).total_seconds()
        await asyncio.sleep(wait_seconds)

        # Send the key
        key = get_weekly_key()
        await channel.send(f"🔑 This week's key: `{key}`")

@client.event
async def setup_hook():
    client.loop.create_task(monday_key_task())

# ---------------------------------------------------------
# COMMANDS
# ---------------------------------------------------------
@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # NEW: Private WeeklyKey command
    if message.content.lower() == "!weeklykey":
        key = get_weekly_key()
        try:
            # DM the user privately
            await message.author.send(f"🔑 This week's key: `{key}`")

            # Tell the channel it was sent privately
            await message.channel.send(
                f"{message.author.mention}, I sent your weekly key in DMs."
            )
        except discord.Forbidden:
            await message.channel.send(
                f"{message.author.mention}, I couldn't DM you — please enable DMs."
            )

    # Old !key command (still works)
    if message.content.lower() == "!key":
        key = get_weekly_key()
        await message.channel.send(f"🔑 This week's key: `{key}`")

    if message.content.lower() == "!hello":
        await message.channel.send("Hey TD! 👋 Your bot is alive and kicking.")

client.run("MTUyMjc3NzIxNjk3MzI3OTIzMg.G-V-Uw.SNUn0qkZE7d94aopliRw3F23BhsDhgZuvVA3l4")


