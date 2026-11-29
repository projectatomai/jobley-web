# Jobley website

Jobley is the volunteer work board at [jobley.ai](https://jobley.ai/). This is the open-source, static edition of the website: the homepage, volunteer roles and guides, career directory and search, and help pages. Use it to see how the board works, contribute improvements, or adapt the software for a board of your own.

## Run locally

Use Python 3.9 or later. No API keys, database, packages, or build-time network access are required.

```sh
python3 tools/build-site.py
python3 tools/check-build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [localhost:8000](http://localhost:8000/). The volunteer board and career directory work in a browser. Links marked Glimmer are outbound app links and need Glimmer installed. Serve the generated `dist/` directory as the root of a static site. If you adapt it to your domain, change `DOMAIN` in the generator and update the outbound links for your board.

## Contribute

- Edit `tools/atom-volunteer-roles.py` or `tools/glimmer-project-roles.py` for the roster and `tools/learning-paths.py` for guides.
- Edit `tools/build-site.py` for page structure and `assets/` for browser code and styles.
- Rebuild and run the link check before opening a pull request. Do not commit generated `dist/`, credentials, or private data.

This edition intentionally excludes production and legacy backend endpoints, moderator forms, native apps and installers, deployment configuration, analytics, user records, and artwork whose redistribution rights were not verified. It is not the production deployment repository and loading it does not write to Jobley or Glimmer.

## Licenses and attribution

- Source code and its documentation are under the [MIT License](LICENSE). Jobley, Project ATOM, and third-party names identify the projects referred to; no trademark rights are granted. This snapshot uses a substitute icon instead of bundled product artwork.
- The three self-hosted fonts are licensed separately under SIL Open Font License 1.1. Their notices and licenses are in [assets/fonts/LICENSE.txt](assets/fonts/LICENSE.txt).
- The career directory uses occupation titles and codes from the [U.S. Bureau of Labor Statistics 2018 Standard Occupational Classification](https://www.bls.gov/soc/2018/major_groups.htm), with editorial descriptions and community mappings from Jobley. Linked external resources retain their own rights.
