# Profile maintenance

This repository is designed to be self-contained. No external README widgets or personal access token are required.

- `README.md`: profile composition, professional summary and project links.
- `case-studies/`: non-confidential project summaries.
- `scripts/generate_assets.py`: original theme-aware hero, cards and stack panel.
- `scripts/generate_stats.py`: GitHub-visible aggregate contribution statistics, including anonymized restricted contribution counts.
- `assets/`: generated SVGs checked into the repository.
- `.github/workflows/update-profile.yml`: automatic daily refresh plus manual dispatch.

Regenerate the original visual assets locally with Python 3 (standard library only):

```sh
python3 scripts/generate_assets.py
python3 scripts/generate_stats.py --initial
```

The second command is only for initial setup; it intentionally labels metrics as awaiting their first sync. After the first successful workflow run, use GitHub Actions to refresh the activity panel. If the workflow cannot read contribution-calendar data, it fails safely rather than replacing verified metrics. Enable Contribution settings → Private contributions on the GitHub profile to allow anonymous private contribution counts. The GraphQL query requests only the calendar totals and dates, and the restricted contribution count; it never queries repositories or commits. The private count is not added to the calendar total.

The workflow uses the repository-provided `GITHUB_TOKEN` with `contents: write` solely to commit the refreshed SVGs. No third-party data services are used.
