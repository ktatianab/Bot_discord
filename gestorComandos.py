
from comandoAbs import comandoAbs
import discord
class gestorComandos:
    def __init__(self):
        self.comandos: dict[str, comandoAbs] = {}  # Type hint: diccionario de comandoAbs

    def registrar(self, comando: comandoAbs):
        """Registra un comando que implemente comandoAbs"""
        if not isinstance(comando, comandoAbs):
            raise TypeError("El comando debe implementar comandoAbs")
        
        self.comandos[comando.nombreComando] = comando
        print(f"[Gestor] Comando '{comando.nombreComando}' registrado")
    
    def obtener(self, nombreComando: str) -> comandoAbs:
        """Obtiene un comando por nombre"""
        return self.comandos.get(nombreComando)
    
    def listar(self) -> list[comandoAbs]:
        """Lista todos los comandos registrados"""
        return list(self.comandos.values())
    
    def mostrar_comandos(self):
        """Muestra información de todos los comandos registrados"""
        if not self.comandos:
            print("No hay comandos registrados")
            return
        
        print("\n" + "="*50)
        print("COMANDOS REGISTRADOS EN EL GESTOR:")
        print("="*50)
        for nombre, comando in self.comandos.items():
            print(f"\n• {nombre}:")
            print(f"  Descripción: {comando.descripcionComando}")
            print(f"  Tipo: {type(comando).__name__}")
        print(f"\nTotal: {len(self.comandos)} comandos")
        print("="*50)