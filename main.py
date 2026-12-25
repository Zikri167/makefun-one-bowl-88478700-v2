import os

TEXT = (
    "Fiery buffalo chicken dip: 1 cup rotisserie chicken, cottage cheese, "
    "hot sauce & melty cheddar microwaved bubbly; cool ranch, celery crunch, "
    "tortilla chips (~48g protein, 4 min)."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
