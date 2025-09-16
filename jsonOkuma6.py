
import json
from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns

c = Console()

# ✔️ JSON verisini oku
with open("students copy.json", "r", encoding="utf-8") as f:
    öğrenciler = json.load(f)

# ✔️ Soldaki liste panellerini oluştur
sol_panel_listesi = []

for ogr in öğrenciler:
    içerik = f"""
[bold]Adı:[/] {ogr['ad']}
[bold]Soyadı:[/] {ogr['soyad']}
[bold]No:[/] {ogr['ogrenciNumarasi']}
[bold]Sınıf:[/] {ogr['sinif']}
"""
    panel = Panel(içerik, title=f"👤 {ogr['ad']}", border_style="green")
    sol_panel_listesi.append(panel)

# ✔️ Alt alta göstermek için Group
sol_grup = Group(*sol_panel_listesi)

# ✔️ Sağ panel: seçilen öğrencinin detayları (örnek olarak ilkini alalım)
secilen = öğrenciler[0]

sag_icerik = f"""
[bold]ID:[/] {secilen['id']}
[bold]Adı:[/] {secilen['ad']}
[bold]Soyadı:[/] {secilen['soyad']}
[bold]Öğrenci No:[/] {secilen['ogrenciNumarasi']}
[bold]Doğum Yılı:[/] {secilen['dogum_yili']}
[bold]Sınıf:[/] {secilen['sinif']}
[bold]Kayıt Tarihi:[/] {secilen['kayitTarihi']}
"""

sag_panel = Panel(sag_icerik, title="📌 Seçilen Öğrenci", border_style="magenta")

# ✔️ Columns ile yan yana diz
kolonlar = Columns([sol_grup, sag_panel], expand=True, equal=True)

# ✔️ Ekrana yazdır
c.print(kolonlar)
