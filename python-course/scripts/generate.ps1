# PowerShell script to run the lesson generator with default count (200)
param(
    [int]$Count = 200
)
python .\scripts\generate_lessons.py --count $Count
