# Genesis terrain integration and palaeogeography pilot

Offline, standard-library research tools; no public API change, autonomous scheduling, registry write or scientific acceptance. This update adds the two terrain modules and their regression suites from the cumulative offline archive. Their 32 local tests passed, including 500 synthetic independent flood-fill comparisons. These are not actual Persian Gulf data or historical shoreline validation.

## Reproduce

From the repository root:
```sh
python3 -m unittest discover -s labs/evidence -v
python3 labs/evidence/genesis_terrain_import.py
```

The importer prints the fixed NOAA ETOPO 2022 regional CSV query. Retrieve the exact bytes on an internet-capable trusted machine (one bounded request, no retry). Retain source URL, retrieval time, metadata and SHA-256 independently. Actual response schema has not yet been accepted.

```sh
url=$(python3 labs/evidence/genesis_terrain_import.py)
curl --fail --show-error --max-time 60 --max-filesize 2000000 "$url" -o etopo-gulf.csv
sha256sum etopo-gulf.csv
```

Review actual boundary cells corresponding to the external ocean and save their zero-based row/column index pairs as seeds.json. Then run:

```sh
python3 labs/evidence/genesis_terrain_import.py --csv etopo-gulf.csv --seeds seeds.json --levels -120 -60 -20 0 1
```

The 71 by 101 sampled modern-terrain grid uses 0.1-degree steps; the provider describes the vertical datum as EGM2008. Actual grid bytes are unavailable in the current offline environment. The model uses four-neighbour connectivity and static water thresholds, not flow dynamics, local relative sea-level history, terrain corrections, calibrated uncertainty or historical shoreline reconstruction. The area outputs are nominal spherical sample footprints. Synthetic fixtures never authorize scientific publication.

## Release boundary

The previously validated PR #57 head 16aabe8c4de9a1f93beafe55f27ebacbdc4ef470 is the parent; it remains unchanged. This is a partial source integration, not the entire cumulative offline archive. Other offline investigation, astronomy, falsification, comparative, multidisciplinary and chronology additions remain to be integrated and validated separately. No production deployment requested, no Vercel settings or billing changes. GitHub's integration may automatically attempt a preview.
