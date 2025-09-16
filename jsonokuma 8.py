from rich.console import Console, Group
from rich.panel import Panel
from rich import print, box

c = Console()

# Alt alta gösterilecek paneller
öğeler = Group(
    Panel("📘 Ders Notları", border_style="blue"),
    Panel("📙 Devamsızlık Bilgisi", border_style="red"),
    Panel("📗 Sınav Sonuçları", border_style="green"),
)

# Bu grubu tek bir panel içine al
genel_panel = Panel(öğeler, title="📚 Öğrenci Özeti", border_style="magenta")

# Ekrana yazdır
c.print(genel_panel)





from rich.table import Table

table1 = Table(title="Dersler", box=box.SIMPLE_HEAD)
table1.add_column("Ders", justify="left")
table1.add_row("Matematik")

table2 = Table(title="Notlar")
table2.add_column("Not")
table2.add_row("85")

panel = Panel(
    Group(table1, table2),
    title="📑 Öğrenci Detayları",
    border_style="cyan"
)

c.print(panel)
