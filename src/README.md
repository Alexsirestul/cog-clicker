# Source for the Hidden Gears update (not live yet)

- `index.html`: the game source, also the claude.ai artifact version.
- `build_pwa.py`: builds the GitHub Pages copy (root `index.html` and `sw.js`).
- `make_dev.py`: builds the local dev file with everything unlocked.

To ship: copy the root `index.html` and `sw.js` from this branch onto `main`. Leave `src/` off `main`.
