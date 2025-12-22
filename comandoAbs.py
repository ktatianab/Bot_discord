import discord
from discord.ext import commands
#Clase abstracta
from abc import ABC, abstractmethod
import time

class comandoAbs (ABC):

    @property
    @abstractmethod 
    def nombreComando(self)-> str:
        #Almacena el nomnbre del comando
        pass

    @property
    @abstractmethod 
    def descripcionComando(self)-> str:
        #Almacena la descripción del comando        
        pass

    @abstractmethod
    async def ejecutar(self, ctx: commands.Context, *args) -> None:
        #Ejecuta la lógica del comando
        pass

