# TODO: Import datetime, Path, and random
from datetime import datetime, timedelta
from pathlib import Path
import random



folder = Path(__file__).parent
names_file = folder / "data" / "attendees.txt"
print()

names = names_file.read_text().splitlines()
print(names)

# TODO: Build the path to data/attendees.txt next to this file with Path(__file__).parent
# TODO: Read the names, one per line
print()
print("***************WINNER!!!!!****************")
print(f"Congratulations:", random.choice(names))
print("***************WINNER!!!!!****************")
print()
# TODO: Pick one random winner
# TODO: Print "2026-12-16 10:42 Winner: Carla Diaz" with the current date and time
