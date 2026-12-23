# Forest change dashboard

Interactive companion to a forthcoming article in The Conversation by Aaron Weiskittel, Adam Daigneault, and Christopher Woodall. It shows net change in forest area across the lower 48 states from repeat visits to US Forest Service FIA plots.

Status: draft. The estimates have not been peer reviewed.

## Files

| File | What it is |
|---|---|
| index.html | The whole page, with its data embedded. No build step and no server. |
| places.txt | ZIP codes and town names for the place search, loaded only when used. See PLACES_LICENSE.txt. |
| dash_hex75.csv, dash_hex100.csv, dash_hex150.csv | 75, 100 and 150 km hexagon summaries: plots, percent forest, land area, and net change (percent of land a year) with standard errors for four views. |
| dash_state.csv | State totals in acres a year, with standard errors, by land use. |
| dash_region.csv | Region and national totals in acres a year, with standard errors. |
| build/dash.R | Builds the three tables from public FIA tables. |
| build/make_json.py | Packs the tables and state outlines into the data block in index.html. |
| build/template.html | The page without its data. |

## Data rules

Only summaries by hexagon, state, and region are here. No plot records and no plot locations are included. Hexagons were assigned from the public plot locations.

## Checks

The hexagon values for development and farming equal those behind the article map (maximum difference under 1e-15). State gains and losses agree with the earlier state table in holoros/forest-netchange to within 0.14%. Region totals equal the figures in the article.

Analysis code: https://github.com/holoros/forest-netchange

Archived tables and code: https://doi.org/10.5281/zenodo.25522573 (Zenodo; this DOI points to the latest version).
