# Maintaining Blue Ocean

Edit the introduction and project cards in `README.md`. The illustration and icons are local SVGs. Keep their paths relative so previews also work on branches.

## Public data

Run `python scripts/update_all.py` with Python 3.10+ from the repository root. The script uses the standard library and public GitHub REST endpoints. An optional `GITHUB_TOKEN` raises the API limit. Never store it in this repository.

- **Public repos** counts the owner’s public repositories, including forks.
- **Languages** counts distinct languages reported by GitHub across public, non-fork projects, excluding this profile. It measures detection, not proficiency.
- **Public PRs** counts all public pull requests authored by friebrownie, including work in personal repositories. It does not measure merged changes.
- **Open source** lists selected external pull requests. Edit `PULLS` in the script to change the selection. GitHub supplies the status of each request. Text outside the marked block and the activity image’s alternative text stays untouched.

The **Refresh Blue Ocean** workflow runs on Mondays at 12:27 UTC or manually from Actions on main. It needs only repository contents write access to publish changed figures. A failed API request stops publication. When the data stays the same, no commit is created.

The earlier design is available on `backup/profile-before-blue-ocean`.
