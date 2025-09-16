from rich.console import Console, Group
from rich.panel import Panel
from rich import print, box
from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns
from rich.table import Table

c = Console()

# Grup içeriği (sol panel)
öğeler = Group(
    Panel("📘 Ders Notları", border_style="blue"),
    Panel("📙 Devamsızlık Bilgisi", border_style="red"),
    Panel("📗 Sınav Sonuçları", border_style="green"),
)

sol_panel = Panel(öğeler, title="📚 Öğrenci Özeti", border_style="magenta")

# Sağ panel - tablo
tablo = Table(title="📌 Öğrenci Bilgisi", show_lines=True)
tablo.add_column("Alan", style="bold green")
tablo.add_column("Değer", style="white")
tablo.add_row("Adı", "Ali")
tablo.add_row("Soyadı", "Yılmaz")
tablo.add_row("Numara", "101")
tablo.add_row("Sınıf", "10-A")

sag_panel = Panel(tablo, title="🔍 Detaylar", border_style="cyan")

# Columns ile yanyana diz, ama spacing az!
ekran = Columns([sol_panel, sag_panel], expand=True, equal=True, padding=1)

# Yazdır
c.print(ekran)
