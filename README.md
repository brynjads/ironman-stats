# Ironman Race Explorer

Interactive charts of overall / swim / bike / run times per race (best, average, top 5% or 10% average, or the top 5% or 10% cutoff, i.e. the time needed to make it), for all athletes, men, women or any age group: against number of participants, as a ranking, or as a yearly trend.

## Publish on GitHub Pages
1. Create a new GitHub repository (e.g. `ironman-explorer`).
2. Upload `index.html`, `data.js`, the `data/` folder (and optionally `build_data.py`, `README.md`) to the repo root.
3. Go to **Settings → Pages**, set Source to **Deploy from a branch**, branch `main`, folder `/ (root)`, and Save.
4. After a minute the site is live at `https://<your-username>.github.io/ironman-explorer/`.

## Updating the data
`python3 build_data.py` regenerates `data.js` (race list) and `data/<group>.js` (one file per group: All, Men, Women and each age group, loaded by the page when picked); it needs `pandas`. It reads `../IM_data_from_2010.csv` by default (the CSV lives in the parent `Projects` folder, since it is too large for GitHub); pass another path as an argument to override. Commit the new `data.js` and the `data/` folder.

## Statistics
- Top 5% / 10% averages and cutoffs are of each group's counted athletes in that race (rounded up, so at least one athlete). Averages, top-% values and cutoffs need at least 20 athletes (10 for an age group) and half of the group's finishers.
- Age groups come from the division column: pros, the 5-year bands, and 80+ (80-84, 85-89 and so on merged). Catch-all divisions such as M70+, plus para and relay entries, are left out of the age groups.
