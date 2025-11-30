Contributing to the Python Course

- Add lessons by editing or creating new files under `course/lessons/`.
- Add examples under `course/examples/` and reference them in the lesson markdown.
- If you want hundreds of lessons, run the generator and then edit placeholder content.
- Use the webapp to preview lessons locally.

Run generator:
```powershell
python scripts/generate_lessons.py --count 200
```

Add new example and test manually:
```powershell
python course/examples/example_151.py
```

When adding advanced game examples, keep them in `games/` as self-contained projects.
