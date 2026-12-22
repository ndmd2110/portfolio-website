# Duc Nguyen — Portfolio

A single-page, static portfolio site. No build step, no dependencies — just `index.html`.

## Deploy on GitHub Pages

1. Create a new public repository on GitHub named **`<your-username>.github.io`**
   (e.g. `ducnguyen.github.io`). Using this exact name makes the site live at `https://<your-username>.github.io`.
2. Upload `index.html` (and this README) to the root of the repo — either drag-and-drop via **Add file → Upload files**, or:
   ```bash
   git init
   git add .
   git commit -m "Initial portfolio"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-username>.github.io.git
   git push -u origin main
   ```
3. In the repo go to **Settings → Pages**, set **Source: Deploy from a branch**, branch **main**, folder **/ (root)**, and save.
4. Wait a minute or two, then open `https://<your-username>.github.io`.

> Using a different repo name (e.g. `portfolio`) also works — the site will be at `https://<your-username>.github.io/portfolio/`.

## Editing

- **GitHub / LinkedIn links:** search `index.html` for `href="#"` in the Contact section and replace with your profile URLs.
- **Colors:** change the CSS variables at the top of the `<style>` block (`--accent`, `--bg`, etc.). Dark mode follows the visitor's system setting.
- **New project:** copy an `<article class="card reveal">…</article>` block inside the Projects section.

## Side B cover art

Every image in the `covers` folder is shown automatically in the Side B background (jpg, jpeg, png, webp, gif).

- **On GitHub Pages:** just upload new images to `covers/`. The site asks GitHub which files are in the folder, so new covers show up by themselves.
- **On your own computer:** after adding or removing images, run `py update-covers.py` in this folder. It updates `covers/covers.js`, the list the page uses when you open `index.html` directly. Run it before uploading too, so both lists match.
