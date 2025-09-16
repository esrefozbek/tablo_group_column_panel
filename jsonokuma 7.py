import json
from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns
from rich.table import Table
from rich import print, box

c = Console()

# ✔️ JSON verisini oku
with open("students copy.json", "r", encoding="utf-8") as f:
    öğrenciler = json.load(f)

# ✔️ Sol taraftaki panel listesi (özet bilgiler)
sol_panel_listesi = []
for ogr in öğrenciler:
    içerik = f"""
[bold yellow]Adı:[/] {ogr['ad']}
[bold yellow]Soyadı:[/] {ogr['soyad']}
[bold yellow]No:[/] {ogr['ogrenciNumarasi']}
[bold yellow]Sınıf:[/] {ogr['sinif']}
"""
    panel = Panel(içerik, title=f"👤 {ogr['ad']}", border_style="green")
    sol_panel_listesi.append(panel)


# ✔️ Group ile alt alta göster
sol_grup = Group(*sol_panel_listesi)

# ✔️ Sağdaki detaylar için bir tablo oluştur
secilen = öğrenciler[2]  # örnek olarak ilk öğrenciyi seçtik

sag_tablo = Table(title="📌[bold green] Seçilen Öğrenci Bilgisi[/]", show_lines=False, border_style="grey53", box=box.HORIZONTALS)
sag_tablo.add_column("Alan", style="bold cyan", no_wrap=True)
sag_tablo.add_column("Değer", style="bold white")

# Alanları sırayla tabloya ekle
sag_tablo.add_row("ID", str(secilen["id"]))
sag_tablo.add_row("Ad", secilen["ad"])
sag_tablo.add_row("Soyad", secilen["soyad"])
sag_tablo.add_row("Öğrenci No", secilen["ogrenciNumarasi"])
sag_tablo.add_row("Doğum Yılı", secilen["dogum_yili"])
sag_tablo.add_row("Sınıf", secilen["sinif"])
sag_tablo.add_row("Kayıt Tarihi", secilen["kayitTarihi"])

# Sağ panel olarak tabloyu panele saralım
sag_panel = Panel(sag_tablo, border_style="bold red")

# ✔️ Columns ile iki tarafı yan yana koy
kolonlar = Columns([sol_grup, sag_panel], expand=True, equal=True)

# ✔️ Yazdır
c.print(kolonlar)
