# Profile maintenance

This repository is designed to be self-contained. No external README widgets or personal access token are required.

- `README.md`: profile composition, professional summary and project links.
- `case-studies/`: non-confidential project summaries.
- `scripts/generate_assets.py`: original theme-aware hero, cards and stack panel.
- `scripts/generate_stats.py`: public repository and GitHub-visible contribution statistics.
- `assets/`: generated SVGs checked into the repository.
- `.github/workflows/update-profile.yml`: automatic daily refresh plus manual dispatch.

Regenerate the original visual assets locally with Python 3 (standard library only):

```sh
python3 scripts/generate_assets.py
python3 scripts/generate_stats.py --initial
```

The second command is only for initial setup; it intentionally labels metrics as awaiting their first sync. After the first successful workflow run, use GitHub Actions to refresh the activity panel. If the workflow token cannot read contribution-calendar data, repository metrics still update, and the dashboard clearly reports the unavailable calendar. The workflow never queries private repository lists or publishes their details.

The workflow uses the repository-provided `GITHUB_TOKEN` with `contents: write` solely to commit the refreshed SVGs. No third-party data services are used.
