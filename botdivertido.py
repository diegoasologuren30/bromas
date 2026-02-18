import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot listo como {bot.user}")

@bot.command()
async def hola(ctx):
    await ctx.send("!Hola humano!")

@bot.command()
async def dado(ctx):
    numero = random.randint(1,6)
    await ctx.send(f" Te salió: {numero}")

@bot.command()
async def broma(ctx):
    bromas = [
        "¿Por que el programador rompio con su novia? Porque no habia quimica.",
        "Hay 10 tipos de personas... las que entienden binario y las que no.",
        "Mi codigo no tiene errores, solo caracteristicas inesperadas."
    ]

    await ctx.send(random.choice(bromas))

@bot.command()
async def piedra(ctx, eleccion):
    opciones = ["piedra","papel","tijera"]
    bot_eleccion = random.choice(opciones)

    if eleccion not in opciones:
        await ctx.send("Elige: piedra, papel o tijera")
        return
    
    if eleccion == bot_eleccion:
        resultado = "!Empate¡"
    elif (eleccion == "piedra" and bot_eleccion == "tijera") or \
         (eleccion == "papel" and bot_eleccion == "piedra") or \
         (eleccion == "tijera" and bot_eleccion == "papel"):
        resultado = "!Ganaste¡"
    else:
        resultado = "Perdiste" 
    
    await ctx.send(f"Yo elegi {bot_eleccion} {resultado}")

bot.run("MTQ3MjY4Mjg1NTY2OTk2MDcxNA.GL4MJv.IAisGeI0Ezws_hgC2hreZHM-jdtHHwj_8i1Ubs")
     