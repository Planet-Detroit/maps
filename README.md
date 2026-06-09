# Planet Detroit Maps

Interactive maps embedded in planetdetroit.org articles via iframe. Hosted on GitHub Pages at **https://planet-detroit.github.io/maps/**.

## Current maps

| Map | Folder | Live URL | WordPress embed |
|-----|--------|----------|-----------------|
| GLWA Lead Exceedance | `lead-exceedance/` | [View](https://planet-detroit.github.io/maps/lead-exceedance/) | `<iframe src="https://planet-detroit.github.io/maps/lead-exceedance/" ...>` |

## How it works

Each map is a self-contained folder with an `index.html` (plus any data files like GeoJSON or CSV). GitHub Pages serves the entire repo from the `main` branch root, so `lead-exceedance/index.html` becomes `planet-detroit.github.io/maps/lead-exceedance/`.

Deployment is automatic — push to `main` and the GitHub Actions workflow (`.github/workflows/pages.yml`) deploys within a couple minutes.

## How to add a new map

1. Create a new folder at the repo root (e.g. `my-new-map/`)
2. Add an `index.html` file with the map — keep it self-contained (inline CSS/JS, or reference CDN libraries)
3. Include any data files (GeoJSON, CSV) in the same folder
4. Push to `main`
5. Embed in WordPress with: `<iframe src="https://planet-detroit.github.io/maps/my-new-map/" width="100%" height="800" style="border:none; max-width:980px;" loading="lazy" title="Map description"></iframe>`
6. Update the table above

## How to update an existing map

Edit the files in the map's folder and push to `main`. The iframe URL doesn't change, so the WordPress embed updates automatically.

## Local files

Source data and working files for each map are kept locally at `/Users/user/projects/maps/` (not in this repo). Only the final HTML and data files needed for the live embed go here.
