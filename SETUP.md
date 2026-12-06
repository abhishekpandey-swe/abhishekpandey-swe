# Deploy the editorial profile

This package targets the public [abhishekpandey-swe/abhishekpandey-swe](https://github.com/abhishekpandey-swe/abhishekpandey-swe) profile repository.

1. Extract the ZIP and copy its contents into the root of a working copy of the profile repository. Include the hidden `.github` directory. The existing profile README will be replaced in your working copy. Leave the Solar System SVGs in place so you can roll back.
2. Commit the package on a preview branch. Open that branch’s README on GitHub and check the portrait, both activity cards, both three-card rows, and the contact links. Preview on desktop and mobile.
3. Merge into the default branch, `main`. In **Actions → Update editorial profile**, select **Run workflow** on `main`. Confirm a green run and check the dates in `data/contributions.json` alongside the activity cards. A run with identical data produces no commit.
4. GitHub queues refreshes once daily at 03:23 UTC (08:53 IST). Changes to the workflow, renderer, collector or ASCII portrait on `main` also trigger a refresh. The job uses the repository’s built-in token with `contents: write`. The repository must allow GitHub Actions and permit the Actions bot to push updates to the default branch. If a branch rule rejects the push, check the failure in the job log.

To revert, revert the merge or commit that deployed the package. Review existing workflows separately if they write to the same paths.

## Refresh or edit locally

Requires Python 3.13. The refresh scripts use the standard library.

```sh
python scripts/fetch_contributions.py
python scripts/render_cards.py
```

The collector reads GitHub’s public contribution calendar, which may include anonymized private activity if you display it on your profile. It stores dates, counts and intensity levels over a rolling 365-day UTC-date window. The latest date may still be in progress. The activity chart sums the same days into calendar months. Both streaks are measured within that window. A streak ending yesterday counts as current when today has no contributions.

If GitHub changes its calendar markup or returns incomplete data, the collector fails before replacing the JSON. The workflow stops before publishing and leaves the last successful snapshot in the repository. Check the Actions log and update the parser if the markup changed.

The portrait is generated from your public GitHub avatar at packaging time. To change it, use a centered photo you want published. The generator saves a square PNG and ASCII text, then the renderer embeds the text in the hero SVG.

```sh
python -m pip install -r requirements.txt
python scripts/generate_ascii.py path/to/photo.png
python scripts/render_cards.py
```

The three flagship projects are marked **Planned**. When a project repository is ready, update its card in `scripts/render_cards.py`, regenerate the SVGs, and link the card to the repository in `README.md`.
