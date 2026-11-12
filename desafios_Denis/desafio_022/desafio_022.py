#Esse daqui eu não soube fazer


from rich import print
from rich.table import Table
from rich.panel import Panel


class Controle:
    """Classe para representar um controle"""

    def __init__(self, ligado: bool=False, volume: int=1, canal: int = 1) -> None:
        self.ligado = ligado
        self.volume = volume
        self.canal = canal

    @property
    def volume(self):
        return self._volume

    @volume.setter
    def volume(self, comando: str) -> None:
        if comando == "-":
            self.volume -= 1
        elif comando == "+":
            self.volume += 1


    @property
    def canal(self):
        return self._canal

    @canal.setter
    def canal(self, comando: str) -> None:
        if comando == "<":
            self._canal -= 1
        elif comando == ">":
            self._canal += 1


    def limitador_volume(self) -> None:
        if self.volume < 1:
            self.volume = 1
        elif self.volume > 5:
            self.volume = 5

    @staticmethod
    def frame() -> None:
        painel = Table()
        painel.add_column("Controle", justify="center", style="blue", width=35)
        painel.add_row("< Canal >")
        painel.add_row("- Volume +")
        print(painel)

    def painel(self) -> None:
        mostrador = Panel(f"Canal: {self.canal}\nVolume: {self.volume}",
                          title="Controle", title_align="center", subtitle="Status",
                          subtitle_align="center")
        print(mostrador)


    def pega_opcao(self) -> str|None:
        while True:
            comando = str(input("Qual é a sua opção: ")).strip()[0]
            if len(comando) == 0 or comando not in ("<", ">", "+", "-"):
                self.frame()
                print("[red]Comando inválido. Tente novamente[/red]")
                continue
            else:
                return comando


controle = Controle()
controle.painel()
controle.pega_opcao()