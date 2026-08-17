from asyncio import run

import discord
from discord.ext import commands # discord extention inside discord
import logging #log for errors and stuff
import dotenv 
from dotenv import load_dotenv #boom the environment
import os

import picture #like its in
import battery

load_dotenv()
token = os.getenv('DISCORD_TOKEN') # tells the code to use this token so it can talk

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w') #log file crazy tab insta writes
intents = discord.Intents.default() #default intents
intents.message_content = True #allows the bot to read messages
intents.members = True #allows the bot to read members

bot = commands.Bot(command_prefix='!', intents=intents) #prefix for commands

@bot.event
async def on_ready(): #when the bot is ready
    print(f'Henlo, i, {bot.user.name} wake.') #prints the bot name and id


@bot.event
async def on_message(message): #when a message is sent
    if message.author == bot.user: #if the message is from the bot
        return #do nothing

    await bot.process_commands(message) #process commands

@bot.command()
async def hello(ctx): 
    await ctx.send(f"henlo I am training to become a wise elder, as part of my training I must assist my elder's friends 😀")
    await ctx.send(f"Here is how I can help you:")
#add image folder with random image shown

@bot.command()
async def selfie(ctx):
    await ctx.send(f"Hold on let me find my elder to get a shot!")
    await run(picture.take_selfie) #run the picture.py file and take a selfie
    await ctx.send(file=discord.File('/DCIM/termux/1.jpg')) #send the selfie to the channel



@bot.command() 
async def battery(ctx):
    await ctx.send(f"BATTERY!!!!!")
    await run(battery.get_battery_status) #run the battery.py file and get the battery status
    await ctx.send(f"Battery status: {battery.get_battery_status()}") #send the battery status to the channel

print(token)
bot.run(token, log_handler=handler, log_level=logging.DEBUG) #run the bot with the token


