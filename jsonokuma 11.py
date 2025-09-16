from rich.console import Console, Group
from rich.panel import Panel
from rich.live import Live
from time import sleep

console = Console()

def get_dynamic_group(i):
    panel1 = Panel(f"⏱️ Sayaç: {i}", title="Zamanlayıcı", border_style="green")
    panel2 = Panel("📘 Sabit Bilgi", title="Bilgi", border_style="blue")
    return Group(panel1, panel2)

with Live(get_dynamic_group(0), refresh_per_second=4, screen=False) as live:
    for i in range(10):
        sleep(1)
        live.update(get_dynamic_group(i))
