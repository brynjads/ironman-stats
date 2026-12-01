# Ironman Race Explorer

Interactive charts of the fastest overall / swim / bike / run times per race vs. number of participants.

## Publish on GitHub Pages
1. Create a new GitHub repository (e.g. `ironman-explorer`).
2. Upload `index.html`, `data.js` (and optionally `build_data.py`, `README.md`) to the repo root.
3. Go to **Settings → Pages**, set Source to **Deploy from a branch**, branch `main`, folder `/ (root)`, and Save.
4. After a minute the site is live at `https://<your-username>.github.io/ironman-explorer/`.

## Updating the data
`python3 build_data.py IM_data_from_2010.csv` regenerates `data.js` (needs `pandas`). Commit the new file.
