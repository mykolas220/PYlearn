import os
from flask import Flask, render_template, abort, send_file, request, jsonify, send_from_directory
from pathlib import Path
import markdown
import subprocess

BASE_DIR = Path(__file__).resolve().parents[1]
LESSONS_DIR = BASE_DIR / 'course' / 'lessons'
EXAMPLES_DIR = BASE_DIR / 'course' / 'examples'

app = Flask(__name__)

@app.route('/')
def index():
    lessons = []
    for path in sorted(LESSONS_DIR.glob('*.md')):
        lessons.append(path.name)
    return render_template('index.html', lessons=lessons)

@app.route('/lesson/<path:lesson>')
def lesson(lesson):
    lesson_path = LESSONS_DIR / lesson
    if not lesson_path.exists():
        abort(404)
    md_text = lesson_path.read_text(encoding='utf-8')
    html = markdown.markdown(md_text)

    # find matching example
    base = lesson_path.stem
    # find files in examples that start with example_XXX
    example_file = None
    for ex in EXAMPLES_DIR.iterdir():
        if ex.is_file() and ex.name.startswith('example_' + base.split('_')[1]):
            example_file = ex.name
            break

    return render_template('lesson.html', content=html, lesson=lesson, example_file=example_file)


@app.route('/run_code', methods=['POST'])
def run_code():
    data = request.get_json() or {}
    code = data.get('code', '')
    if not code:
        return jsonify({'ok': False, 'error': 'No code provided'})
    try:
        # run code as a subprocess
        import tempfile
        import sys
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.py')
        tmp.write(code.encode('utf-8'))
        tmp.close()
        result = subprocess.run([sys.executable, tmp.name], capture_output=True, text=True, timeout=5)
        return jsonify({'ok': True, 'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr})
    except subprocess.TimeoutExpired:
        return jsonify({'ok': False, 'error': 'Timeout while running code'})
    except Exception as ex:
        return jsonify({'ok': False, 'error': str(ex)})


@app.route('/check', methods=['POST'])
def check():
    data = request.get_json() or {}
    code = data.get('code', '')
    lesson = data.get('lesson', '')
    if not code:
        return jsonify({'ok': False, 'error': 'No code provided'})

    # Look for expected output inside the example file
    expected = None
    if lesson:
        try:
            lesson_file = LESSONS_DIR / lesson
            if lesson_file.exists():
                text = lesson_file.read_text(encoding='utf-8')
                # Expect `EXPECTED: <text>` in the Lesson's Example section or Example file
                import re
                match = re.search(r'EXPECTED:\s*(.+)', text)
                if match:
                    expected = match.group(1).strip()
        except Exception:
            expected = None

    # fallback: read example file if present
    if not expected and lesson:
        # find matching example file
        for ex in EXAMPLES_DIR.iterdir():
            if ex.is_file() and ex.name.startswith('example_' + lesson.split('_')[1]):
                try:
                    txt = ex.read_text(encoding='utf-8')
                    import re
                    m = re.search(r'EXPECTED:\s*(.+)', txt)
                    if m:
                        expected = m.group(1).strip()
                except Exception:
                    pass
                break

    # run code
    import tempfile, sys
    try:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.py')
        tmp.write(code.encode('utf-8'))
        tmp.close()
        result = subprocess.run([sys.executable, tmp.name], capture_output=True, text=True, timeout=5)
        out = result.stdout.strip()
        if expected is None:
            return jsonify({'ok': True, 'stdout': out, 'stderr': result.stderr})
        else:
            if expected == out:
                return jsonify({'ok': True, 'stdout': out, 'stderr': result.stderr})
            else:
                return jsonify({'ok': False, 'stdout': out, 'stderr': result.stderr, 'error': f'Expected: {expected!r} but got {out!r}'})
    except subprocess.TimeoutExpired:
        return jsonify({'ok': False, 'error': 'Timeout while running code'})
    except Exception as ex:
        return jsonify({'ok': False, 'error': str(ex)})

@app.route('/download/<path:lesson>')
def download(lesson):
    lesson_path = LESSONS_DIR / lesson
    if not lesson_path.exists():
        abort(404)
    return send_file(lesson_path, as_attachment=True)

@app.route('/run_example')
def run_example():
    example = request.args.get('ex')
    if not example:
        return jsonify({'ok': False, 'error': 'Missing ex param'})
    example_path = EXAMPLES_DIR / example
    if not example_path.exists():
        return jsonify({'ok': False, 'error': 'Example not found'})

    # For safety, run snippet with limited time and capture output
    try:
        import sys
        result = subprocess.run([sys.executable, str(example_path)], capture_output=True, text=True, timeout=7)
        return jsonify({'ok': True, 'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr})
    except subprocess.TimeoutExpired:
        return jsonify({'ok': False, 'error': 'Timeout while running example'})
    except Exception as ex:
        return jsonify({'ok': False, 'error': str(ex)})


@app.route('/example_src/<path:filename>')
def example_src(filename):
    # Safely serve example files for the editor to load
    try:
        return send_from_directory(str(EXAMPLES_DIR), filename)
    except Exception:
        abort(404)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '127.0.0.1')
    print(f"Starting Python Course webapp on http://{host}:{port}")
    app.run(debug=True, host=host, port=port)
