# Ironman Race Explorer

Interactive charts of the best or average overall / swim / bike / run times per race, for all athletes, men or women: against number of participants, as a ranking, or as a yearly trend.

## Publish on GitHub Pages
1. Create a new GitHub repository (e.g. `ironman-explorer`).
2. Upload `index.html`, `data.js` (and optionally `build_data.py`, `README.md`) to the repo root.
3. Go to **Settings → Pages**, set Source to **Deploy from a branch**, branch `main`, folder `/ (root)`, and Save.
4. After a minute the site is live at `https://<your-username>.github.io/ironman-explorer/`.

## Updating the data
`python3 build_data.py` regenerates `data.js` (needs `pandas`). It reads `../IM_data_from_2010.csv` by default (the CSV lives in the parent `Projects` folder, since it is too large for GitHub); pass another path as an argument to override. Commit the new `data.js`.
