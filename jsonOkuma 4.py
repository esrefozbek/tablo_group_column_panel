import json
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align

c = Console()

# Örnek veri (students.json yerine)
ogrenci = {
    "id": 1,
    "ad": "Ali",
    "soyad": "Yılmaz",
    "ogrenciNumarasi": "123456",
    "dogum_yili": "2005",
    "sinif": "11A",
    "kayitTarihi": "2023-09-01 14:33:22"
}

# ✔️ Panel 1: Öğrenci bilgisi (şekilli sözlük gibi)
def şekilliSözlük(veri):    
    metin = "[bold yellow]{[/]\n"
    for key, value in veri.items():
        metin += f"  '{key}': {value}\n"
    metin += "[bold yellow]}[/]"
    return Panel.fit(metin, title="📘 Öğrenci", subtitle="Detay", border_style="green")

# ✔️ Panel 2: Ek bilgi
ek_panel = Panel.fit("📌 Bu öğrenci 2023 yılında kayıt olmuştur.", title="Not", border_style="magenta")

# ✔️ Başlık (Text nesnesi)
baslik = Text("📚 Öğrenci Bilgi Sistemi", style="bold underline cyan", justify="center")

# ✔️ Alt bilgi (uyarı gibi)
alt_bilgi = Text("⚠️ Bu bilgiler sadece eğitim amaçlıdır.", style="italic red", justify="center")

# ✔️ Grid içinde yan yana hizala
grid = Table.grid(expand=True)
grid.add_row(şekilliSözlük(ogrenci), ek_panel)

# ✔️ Hepsini Group ile topla
ekran = Group(
    Align.center(baslik),
    grid,
    Align.center(alt_bilgi)
)

# ✔️ Konsola bastır
c.print(ekran)
