import discord
from bot_logic import gen_pass
from bot_logic import get_duck_image_url
from bot_logic import get_dog_image_url
from bot_emoji import gen_emoji
from discord.ext import commands
import random
import os
from logic import clasificador

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("Hi!")

@bot.command()
async def bye(ctx):
    await ctx.send("😔")

@bot.command()
async def pls_bot_i_need_this(ctx):
    await ctx.send("-bot trying not to laugh-")

@bot.command()
async def password(ctx, caracteres: int):
    await ctx.send(gen_pass(caracteres))

@bot.command()
async def emoji(ctx):
    await ctx.send(gen_emoji(1))

@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(left + right) 

@bot.command()
async def multiply(ctx, left: int, right: int):
    await ctx.send(left * right) 

@bot.command()
async def square(ctx, left: int):
    await ctx.send(left * left) 

@bot.command()
async def meme(ctx):
    with open("memes.jpg", "rb") as f:
        memes = discord.File(f)
    await ctx.send(file=memes)

@bot.command()
async def meme_aleatorio(ctx):

    meme = os.listdir("image")
    random.choice(meme)
    with open(f"images/{meme}", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command('dog')
async def dog(ctx):
    '''Una vez que llamamos al comando dog, 
    el programa llama a la función get_dog_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

@bot.command()
async def detect(ctx) :
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./images/{file_name}")
            await ctx.send(clasificador(f"./images/{file_name}"))
    else:
        await ctx.send("No file received.")

bot.run("token")