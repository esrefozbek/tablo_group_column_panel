from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import json

c = Console()



from rich.prompt import Prompt

#secim = Prompt.ask("Ne yapmak istiyorsun?", choices=["listele", "ara", "ekle", "çık"], default="listele")


with open("students copy.json", "r", encoding="utf-8") as jsonFile:
    mevcut_veriler = json.load(jsonFile)

sözlük = mevcut_veriler[0]

def şekilliSözlük(veri):    
    metin = "[bold yellow]{[/]\n"
    for key, value in veri.items():
        metin += f" '{key}': {value}\n"
    metin += "[bold yellow]}[/]"
    return Panel.fit(metin, title="Sözlük", subtitle="Durum", border_style="green")

panel1 = şekilliSözlük(sözlük)
panel2 = Panel.fit("📌 Ek bilgi veya başka bir açıklama", title="Not", border_style="magenta")
panel3 = Panel("❔ Bilgi yok", border_style="grey37")

# Grid table
grid = Table.grid()
grid.add_row(panel1, panel2, panel3)
grid.add_row(Panel("Alt satır", border_style="red"), Panel("Başka panel"), Panel("Başka panel"))
grid.add_row(Panel("Alt satır", border_style="blue"), Panel("Başka panel"), Panel("Başka panel"))
grid.add_row(panel1, panel2, panel3)

c.print(grid)

