"""
A lesson generator script to scaffold lesson markdown files and example code files.

Usage:
    python scripts/generate_lessons.py --count 200

This will create `count` lessons across categories and levels.

Categories & default ranges (customizable):
- 1-50: Basics (print, variables, types, input)
- 51-100: Console Apps & Control Flow
- 101-150: GUI Apps and small utilities (Tkinter / Flask)
- 151-200: 2D Games with Pygame
- 201-250: 3D Intro with Ursina/Panda3D
"""

import os
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
LESSONS_DIR = BASE_DIR / 'course' / 'lessons'
EXAMPLES_DIR = BASE_DIR / 'course' / 'examples'

CATEGORY_MAP = [
    (1, 50, 'Basics'),
    (51, 100, 'Console Apps'),
    (101, 200, 'GUI Apps'),
    (201, 400, '2D Games'),
    (401, 700, 'Advanced 2D / Game Systems'),
    (701, 1000, '3D & Advanced Topics'),
]

TEMPLATE_MD = """# Level {level} — {title}

Category: {category}

## Goal
{goal}

## Explanation
{explanation}

## Exercise
{exercise}

## Example
Run the code at `{example_path}` for a demonstration.
"""

EXAMPLE_TEMPLATE_PY = """"""

SIMPLE_CONSOLE_TEMPLATE = '''# Example for Level {level}: {title}

{code}
'''

BASIC_PRINT_CODE = 'print("Hello, this is level {level} — {title}")\n'


def choose_category(level:int):
    for start, end, cat in CATEGORY_MAP:
        if start <= level <= end:
            return cat
    return 'Misc'


def create_lesson(level: int):
    category = choose_category(level)
    title = 'Lesson {}'.format(level)
    goal = f"Learn something useful at level {level} in {category}."
    explanation = 'This lesson is safe, progressive and includes small exercises.'
    exercise = f"Write a short script that prints the lesson number and category."
    example_filename = f"example_{level:03d}.py"

    md = TEMPLATE_MD.format(level=level, title=title, category=category, goal=goal, explanation=explanation, exercise=exercise, example_path=f"course/examples/{example_filename}")

    EXAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    LESSONS_DIR.mkdir(parents=True, exist_ok=True)

    md_path = LESSONS_DIR / f"level_{level:03d}_{category.replace(' ','_')}.md"
    example_path = EXAMPLES_DIR / example_filename

    # Simple sample code per level category
    # Specialize some levels
    specials = {
        20: ('Functions', 'Learn to create and call functions.'),
        30: ('Lists', 'Learn lists and iteration.'),
        40: ('Dictionaries', 'Key-value maps and iteration.'),
        70: ('OOP', 'Create simple classes and objects.'),
        90: ('Files', 'Read & write files.'),
        120: ('Tkinter', 'Simple UI with Tkinter.'),
        140: ('Flask', 'Simple web routes & templates.'),
        170: ('Pygame Sprites', 'Use sprites and groups.'),
        180: ('Pygame Collision', 'Sprite collision detection.'),
        190: ('Physics', 'Basic physics simulation (velocity/accel).'),
        250: ('Sprite Animation', 'Animate sprites with frame updates.'),
        320: ('Pathfinding', 'Implement basic grid A* pathfinding.'),
        430: ('Lighting', 'Basic dynamic lighting and shadows for 2D.'),
        480: ('Tilemaps', 'Tile-based level design, random generation and collision maps.'),
        640: ('Networking', 'Simple multiplayer messaging and sync.'),
        800: ('Shaders & Effects', 'Basic shader concepts for 2D/3D effects.'),
        900: ('Optimization', 'Frame-rate improvements and profiling.')
    }

    if level in specials:
        title = f"Level {level} - {specials[level][0]}"
        explanation = specials[level][1]

    if category == 'Basics':
        code = BASIC_PRINT_CODE.format(level=level, title=title)
        # add an expected output so the checker can use it
        code = "# EXPECTED: Hello, this is level {} — {}\n".format(level, title) + code
    elif category == 'Console Apps':
        code = 'print("This console app is a template for level {}")\n'.format(level)
    elif category == 'GUI Apps':
        code = 'print("GUI app template — for level {} use Tkinter/Flask later")\n'.format(level)
    elif category == '2D Games':
        code = 'print("2D game template — Pygame example placeholder for level {}")\n'.format(level)
    elif category == '3D Games':
        code = 'print("3D game template — Ursina/Panda3D example placeholder for level {}")\n'.format(level)
    else:
        code = BASIC_PRINT_CODE.format(level=level, title=title)

    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md)

    with open(example_path, 'w', encoding='utf-8') as f:
        f.write(SIMPLE_CONSOLE_TEMPLATE.format(level=level, title=title, code=code))

    return md_path, example_path


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--count', type=int, default=1000, help='Number of lessons to generate')
    args = parser.parse_args()

    count = args.count
    for level in range(1, count+1):
        # create expected output for very simple demonstrations so the check can validate
        # embed a short comment in the example file
        pass
        md, ex = create_lesson(level)
        print('Created', md, '->', ex)
