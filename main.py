#importar librerias
import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
from gestorComandos import gestorComandos
from comandosConcretos import *
import webserver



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


#Iniciar gestor de comandos

gestor= gestorComandos()


#crear objetos
objSaludar= saludar()
objAcercarse= acercarse()
objInfo= info()

#registrar comandos
gestor.registrar(objSaludar)
gestor.registrar(objAcercarse)
gestor.registrar(objInfo)


#registrar comandos en discord

@bot.command(name='saludar', help="Saluda al usuario")
async def cmd_saludar(ctx, *, name=None):
    """Comando para saludar"""
    if name is None:
        name = ctx.author.name
    await objSaludar.ejecutar(ctx, name)

@bot.command(name='acercarse', help="Muestra un mensaje filosófico")
async def cmd_acercarse(ctx):
    """Comando con mensaje filosófico"""
    await objAcercarse.ejecutar(ctx)

@bot.command(name='info', help="Muestra información del bot")
async def cmd_info(ctx):
    """Comando de información del bot"""
    await objInfo.ejecutar(ctx)






webserver.keep_alive()



#iniciar
if TOKEN is None:
    print("ERROR: No se encontró el TOKEN. Verifica tu archivo .env")
    print("Asegúrate de tener: DISCORD_TOKEN=tu_token_aquí")
else:
    # iniciar
    if __name__ == "__main__":
        print("Iniciando bot...")
        bot.run(TOKEN)