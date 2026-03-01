import discord # Import the discord library to interact with the Discord API
from discord.ext import commands # Import the commands extension for creating commands easily
from dotenv import load_dotenv # Import the load_dotenv function to load environment variables from a .env file
import os # Import the os module to access environment variables
load_dotenv() # Load environment variables from the .env file
TOKEN = os.getenv("TOKEN") # Get the bot token from the environment variable (make sure to set this in your .env file)

intents = discord.Intents.all() # Enable all intents (you can customize this based on your needs)
bot = commands.Bot(".", intents=intents) # Create a bot instance with default command prefix (you can change this if needed)

bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def coe(ctx: commands.Context):
    # print(f"Command 'coe' was used by {ctx.author} in channel {ctx.channel}") # Log the command usage in the console
    nome = ctx.author # Get the name of the user who used the command
    await ctx.reply(f"Fala {nome.display_name} meu cria! Tudo bem?") # Responds with a greeting when the command is used
# ctx is the context of the command, which includes information about the message, the channel, the author, etc.
# reply is a method that sends a message in the same channel as the command was used, and it can also mention the user who used the command if you want.
# send a message to the channel where the command was used, mentioning the user who used the command and greeting them.

@bot.command()
async def falar(ctx: commands.Context, *, texto: str):
    await ctx.send(texto) # Responds with the text provided by the user when the command is used


bot.run(TOKEN) # Run the bot with the token loaded from environment variables


