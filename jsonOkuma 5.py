from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns

console = Console()

# Sol sütundaki 4 adet panel (Group ile alt alta)
sol_panel = Group(
    Panel("📘 Panel 1", border_style="blue"),
    Panel("📙 Panel 2", border_style="green"),
    Panel("📗 Panel 3", border_style="yellow"),
    Panel("📕 Panel 4", border_style="red")
)

# Sağ sütundaki tek büyük panel
sag_panel = Panel(
    """📌 Sağ taraftaki panel.\nBu panel, dsf34534543dfsdf
    soldaki 4 panelin dsff
    yüksekliğine 
    denk.
    soldaki 4 panelin 
    yüksekliğine 
    denk.
    soldaki 4 panelin 
    yüksekliğine 
    denk.xcvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    """,
    title="Detaylar",
    border_style="magenta"
)

# Yan yana göstermek için Columns
kolonlar = Columns([sol_panel, sag_panel], expand=False, equal=True)

# Ekrana yazdır
console.print(kolonlar)
