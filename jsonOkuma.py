import json
from rich.console import Console; c = Console()
from rich.prompt import Prompt
from rich.panel import Panel
from rich.columns import Columns





# name = Prompt.ask("Enter your name", default="Paul Atreides")

with open("students copy.json", "r") as jsonFile:
    mevcut_veriler = json.load(jsonFile)
    c.print("mevcut_veriler   tipi: ", type(mevcut_veriler))
    # mevcut_veriler=dict(mevcut_veriler)




sözlük =mevcut_veriler[0]

def şekilliSözlük(veri):    
    metin = "[bold yellow]{[/]\n"
    for key, value in veri.items():
        metin += f" '[bold red]{key}[/]': {value}\n"
    metin += "[bold yellow]}[/]"
    return Panel.fit(metin, title="Öğrenci Bilgisi", subtitle="Durum: Geçti", border_style="green")

# Panel'leri oluştur
panel1 = şekilliSözlük(sözlük)
panel2 = Panel.fit("Diğer panel", title="Bilgi", border_style="cyan")

panellerListesi=[panel1, panel2,panel2,panel1,panel1]

# Yanyana göstermek için Columns kullan
c.print(Columns(panellerListesi))