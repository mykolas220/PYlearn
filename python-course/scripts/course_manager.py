import argparse
from pathlib import Path
import subprocess

BASE_DIR = Path(__file__).resolve().parents[1]
LESSONS_DIR = BASE_DIR / 'course' / 'lessons'
EXAMPLES_DIR = BASE_DIR / 'course' / 'examples'


def list_lessons():
    for path in sorted(LESSONS_DIR.glob('*.md')):
        print(path.name)


def view_lesson(lesson):
    path = LESSONS_DIR / lesson
    if not path.exists():
        print('Lesson not found:', lesson)
        return
    print(path.read_text(encoding='utf-8'))


def run_example(example):
    path = EXAMPLES_DIR / example
    if not path.exists():
        print('Example not found:', example)
        return
    subprocess.run(['python', str(path)])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--list', action='store_true')
    parser.add_argument('--view', type=str)
    parser.add_argument('--run', type=str)
    args = parser.parse_args()

    if args.list:
        list_lessons()
    elif args.view:
        view_lesson(args.view)
    elif args.run:
        run_example(args.run)
    else:
        parser.print_help()
