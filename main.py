#importar librerias
import discord
import os
from dotenv import load_dotenv
from discord.ext import commands


#configuracion basica con prefijo y token

load_dotenv() 
TOKEN = os.getenv('DISCORD_TOKEN')
PREFIJO = os.getenv('DISCORD_PREFIX', '!') 

#Configurar el bot
intents = discord.Intents.default()
intents.message_content = True  # Necesario para leer mensajes

#utilizando la libreria, enviandole el prefijo y lo necesario para leer mensajes
bot = commands.Bot(command_prefix=PREFIJO, intents=intents)

#Evento
@bot.event
    #Cuando este listo
async def on_ready():
        #hacer
    print(f'{bot.user.name} se ha conectado a Discord!')
    print(f'ID del bot: {bot.user.id}')
    print('------')

#comando de respuesta
@bot.command(name='ping')
async def ping(ctx):
    #Respuesta
     await ctx.send('Pong!')

@bot.command(name='saludar')
async def saludar(ctx, name):
    await ctx.send(f'¡Hola {name}!, soy un bot en desarrollo')

#iniciar
if TOKEN is None:
    print("ERROR: No se encontró el TOKEN. Verifica tu archivo .env")
    print("Asegúrate de tener: DISCORD_TOKEN=tu_token_aquí")
else:
    # iniciar
    if __name__ == "__main__":
        print("Iniciando bot...")
        bot.run(TOKEN)