Publishing & Distribution Options

This project provides several ways to publish the webapp locally or to a public place. Below are the most typical ways. Choose one or more as you prefer:

1) GitHub Releases (via CI):
 - The repository contains a GitHub Actions workflow `.github/workflows/build-and-release.yml` that builds an exe with PyInstaller and uploads it as an artifact when you push a tag `vX.Y.Z`.
 - To publish: create a Git tag and push it, then add a Release in GitHub or let the workflow publish artifacts.

2) Docker image:
 - Build locally via `.uild_docker.ps1` and push to DockerHub or another registry.
 - Example run: `docker run -p 5010:5000 python-course:latest` then open http://127.0.0.1:5010 in your browser.

3) Traditional packaging:
 - Build local Windows `dist/python-course.exe` via `.uild_exe.ps1` (requires PyInstaller and Windows host).
 - Distribute the `dist` folder contents as a release artifact.

4) Host on a public server / cloud:
 - Use a small VM (Linux) or App Service and run inside Docker or with Python 3.13 installed.
 - If publishing to a public address, be sure to set `HOST=0.0.0.0` in your environment and configure port and firewall rules.

Notes & Considerations
- The default generator creates a large number of lessons — if you plan to publish publicly, decide if you want all placeholder lessons or to author final text for selected lessons.
- GUI libraries (Pygame/Ursina) are not web-friendly and are intended for local runs. Keep them out of server-run contexts.
- Before publishing artifacts, review the `requirements.txt` to confirm package versions are compatible with your target Python version and OS.
