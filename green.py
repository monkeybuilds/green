import os
from datetime import date, timedelta

START_DATE = date(2025, 1, 1)
END_DATE = date(2025, 12, 31)

current = START_DATE

while current <= END_DATE:
    # Skip Sundays (optional – looks more natural)
    if current.weekday() != 6:
        file_name = "data.txt"

        with open(file_name, "a") as f:
            f.write(str(current) + "\n")

        os.system("git add .")
        os.system(
            f'git commit --date="{current} 12:00:00" -m "update {current}"'
        )

    current += timedelta(days=1)