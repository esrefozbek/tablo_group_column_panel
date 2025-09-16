import json
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align
from rich.columns import Columns

c = Console()

with open("students.json", "r", encoding="utf-8") as jsonFile:
    mevcut_veriler = json.load(jsonFile)

def şekilliSözlük(veri):    
    metin = "[bold yellow]{[/]\n"
    for key, value in veri.items():
        metin += f"  '{key}': {value}\n"
    metin += "[bold yellow]}[/]"
    return Panel.fit(metin, title="📘 Öğrenci", subtitle="Detay", border_style="green")

# ✔️ Öğrenci panellerini hazırla
paneller = [şekilliSözlük(veri) for veri in mevcut_veriler]

# ✔️ Diğer sabit paneller / bilgiler
ek_panel = Panel.fit("📌 Bu öğrenci 2023 yılında kayıt olmuştur.", title="Not", border_style="magenta")
baslik = Text("📚 Öğrenci Bilgi Sistemi", style="bold underline cyan", justify="center")
alt_bilgi = Text("⚠️ Bu bilgiler sadece eğitim amaçlıdır.", style="italic red", justify="center")

# ✔️ İçeriği grupla
ekran = Group(
    Align.center(baslik),
    Columns(paneller, expand=True),  # tüm öğrenci panelleri yan yana
    Align.center(ek_panel),
    Align.center(alt_bilgi)
)

# ✔️ Ekrana bas
c.print(ekran)
