# Portfolio automation

The daily `portfolio-metrics` workflow uses the GitHub API and the repository-scoped Actions token to count public repository stars/forks, language bytes, and recent weekly commits from selected original public projects. It excludes the LearnHarness upstream fork, private repositories and the profile repository itself. UTC weeks begin Monday; the current week is partial. Commit counts are default-branch commits returned by GitHub, not all contributions. No PAT is needed. Data failures leave an existing snapshot unchanged; the card labels its UTC snapshot date.

The documentation check validates local Markdown links and SVG XML in this repository. Run `python3 scripts/check_docs.py` locally. Project READMEs retain their original setup instructions. The source of each tile and diagram is committed; no external statistics rendering service is required.
