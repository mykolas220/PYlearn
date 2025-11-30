# Python Game-Centric Learning Course

This is an extensible learning course for Python, focused on games and apps learning path. It starts from the absolute basics and extends to intermediate and advanced 2D and 3D game development.

Key features:
- Clear level progression from the absolute basics to advanced 2D and 3D games
- A Flask-based local web app to browse lessons and run examples
- A lesson generator so you can create hundreds of lessons quickly
- Example exercises: console apps, GUI apps, 2D Pygame projects, and introductory 3D examples

Quick start (Windows PowerShell):

1. Create a virtual environment and install requirements:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install -U pip; pip install -r requirements.txt
```

2. Run the web app locally:

```powershell
cd webapp; .\.\venv\Scripts\Activate.ps1; python app.py
```

If you want a quick way to temporarily expose a local running instance to the web (for demos or sharing), use `ngrok`:

```powershell
.\scripts\expose_ngrok.ps1 -Port 5000
```

The script will start your server and then start ngrok. Visit the ngrok dashboard (http://127.0.0.1:4040) to get the public URL.

If another service is running on port 5000 (e.g. `Voxel Demo Launcher`), run on a different port:

```powershell
setx PORT 5010; python app.py
```

If you want, you can discover which process is occupying port 5000:

```powershell
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000 -ErrorAction SilentlyContinue).OwningProcess
```

3. Visit http://127.0.0.1:5000 to browse lessons.

Alternate quick start (one command) using the start helper script:

```powershell
.\scripts\start_local.ps1 -Port 5000
```


-Course categories & example ranges:
 - Levels 1-50: Basics — print(), variables, loops, functions
 - Levels 51-100: Console Apps — games, utilities, control flow
 - Levels 101-150: GUI/Web Apps — Flask, Tkinter-based local apps (News app example)
 - Levels 151-200: 2D Games — Pygame, game loop, collision, sprites
 - Levels 201-300: Intro to 3D — Ursina / Panda3D

Structure:
- `course/` – Lessons and example projects
- `webapp/` – Flask server to show lessons and descriptions
- `games/` – Example game projects (console, 2D, 3D)
- `scripts/` – Utilities for generating lessons and scaffolding
 - `scripts/generate_lessons.py`: create hundreds of placeholder lessons & examples
 - `scripts/generate_lessons.py`: create hundreds (or thousands) of placeholder lessons & examples — the default now creates 1000

License: CC-BY (adjust as needed).

Happy learning!

Tips & Safeguards:
- When running example scripts through the site (Run Example), they execute on your local machine — only run code you trust.
- Run `python scripts/generate_lessons.py --count 200` to auto-create 200 lesson placeholders (some with example code skeletons).
 - Run `python scripts/generate_lessons.py --count 1000` to auto-create 1,000 lesson placeholders.

Want more lessons?
- Run `python scripts/generate_lessons.py --count 500` to create more placeholders.
- Edit individual `course/lessons/level_XXX_*.md` files to replace placeholder text with explanations and exercises.
- Add example code to `course/examples/example_XXX.py` with runnable code.

Interactive features in the webapp:
 - Run: executes the code currently in the editor and shows stdout/stderr
 - Check: runs the code and validates an `EXPECTED: ...` line in the lesson/example to mark the lesson as completed
 - Load into editor: copies the example code into the editor for you to modify
 - Mark as done: quick local checkbox on the index screen — progress is stored via browser local storage

Notes on running GUI (Pygame / Ursina) examples: Those libraries require display and may block the browser-run check or console-run options; they are most suited for manual testing.

Roadmap / Sample Curriculum Outline:
 - Beginner (1-50): Hello World, variables, types, loops, conditionals, functions, lists, dicts, file IO
 - Mid (51-100): Console apps + small utilities – e.g., number guessing, small CLI tools, serialization
 - Apps (101-150): Local apps in Flask & Tkinter; news app example, storing and loading content
 - 2D Games (151-200): Game loop, sprites, collisions, UI, simple Pong, platformers, top-down shooters
 - 3D Introduction (201-300): Setup with Ursina or Panda3D, primitives, camera controls, transformations, lighting

This scaffold is meant as a large starting point so you can author many lessons and content quickly.

-----------------------------------
Publishing to GitHub & creating a Release (CI-built artifacts)

1) Create a remote repository on GitHub (or use an existing one) and copy its remote URL (HTTPS or SSH):

	e.g. `git@github.com:youruser/python-course.git` or `https://github.com/youruser/python-course.git`

2) Use the helper script to initialize and push to the remote repo (you'll need git and credentials set up):

```powershell
.\scripts\publish_github.ps1 -RemoteUrl "git@github.com:youruser/python-course.git"
```

3) Create a release tag to trigger GitHub Actions build and release flow:

```powershell
.\scripts\create_release_tag.ps1 -Tag "v1.0.0" -Message "Release 1.0.0"
```

4) After CI completes the `dist/python-course.exe` will be available as an artifact and Docker image is prepared (see Actions run details and Artifacts). You can download artifacts from the run or configure additional steps to create a GitHub Release and publish through GitHub UI.

Important notes about publishing:
- You must own / have push access to the remote GitHub repository.
- GitHub Actions is configured to build artifacts for tags matching `v*.*.*` using Windows runners and will upload an exe, and build a Docker image.
- For pushing Docker images to DockerHub via CI, you will need to add DockerHub credentials as repository secrets and update the workflow to login and push.
