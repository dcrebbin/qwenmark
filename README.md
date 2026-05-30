# Qwenmark

A static GitHub Pages dashboard for comparing Cantonese → English LLM translation results and latency.

## Local preview

```bash
python3 -m http.server 8080
```

Open [http://localhost:8080](http://localhost:8080).

## Deploy to GitHub Pages

1. Create a GitHub repository named `qwenmark` (or any name).
2. Push this folder to the repository.
3. In the repo settings, go to **Pages**.
4. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
5. Choose the `main` branch and the `/ (root)` folder.
6. Save. The site will be available at `https://<username>.github.io/qwenmark/`.

## Updating data

Source CSV lives in the langpal-elysia project. To refresh:

```bash
python3 scripts/build-data.py
```

This cleans duplicate headers from the CSV export and writes `data/comparison.json` and `data/comparison.js`.

The site loads data via `comparison.js` so it works when opening `index.html` directly in a browser, not only through a local server.

## Features

- Side-by-side comparison grouped by Cantonese source sentence
- Flat table view with sorting-friendly layout
- Model performance summary (avg / min / max latency)
- Search and filter by model or provider
