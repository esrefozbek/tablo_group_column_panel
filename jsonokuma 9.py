from rich.console import Console, Group
from rich.panel import Panel
from rich import print, box


from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns
from rich.table import Table

c = Console()

# ✔️ Sol taraftaki küçük panelleri Group içinde topla
öğeler = Group(
    Panel("📘 Ders Notları", border_style="blue"),
    Panel("📙 Devamsızlık Bilgisi", border_style="red"),
    Panel("📗 Sınav Sonuçları", border_style="green"),
)

# ✔️ Bu grubu Panel içine al
sol_panel = Panel(
    öğeler,
    title="📚 Öğrenci Özeti",
    border_style="magenta"
)

# ✔️ Sağ tarafta bir tablo (örnek)
tablo = Table(title="📌 Öğrenci Bilgisi", border_style="cyan", show_lines=True)
tablo.add_column("Alan", style="bold green")
tablo.add_column("Değer", style="white")

tablo.add_row("Adı", "Ali")
tablo.add_row("Soyadı", "Yılmaz")
tablo.add_row("Numara", "101")
tablo.add_row("Sınıf", "10-A")
tablo.add_row("Kayıt", "2023-09-01")

sag_panel = Panel(tablo, title="🔍 Detaylar", border_style="cyan")

# ✔️ Columns ile yanyana yerleştir
ekran = Columns([sol_panel, sag_panel], expand=True, equal=True)

# ✔️ Yazdır
c.print(ekran)
