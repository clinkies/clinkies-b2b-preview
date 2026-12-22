# GitHub publishing

Local project: this folder is the Git checkout. Remote: https://github.com/clinkies/clinkies-b2b-preview.git. Branch: `main`, tracking `origin/main`.

## One-time authentication

GitHub browser login and command-line authentication are separate. Use official GitHub CLI device authorisation with the **clinkies** account; never paste a password or access token into project files or chat. Git uses the CLI credential helper locally for this repository.

## Publish an update

From this project folder:

```sh
./scripts/publish.sh "Describe the website update"
```

This rebuilds all pages, validates them, checks that the remote and branch match, fetches GitHub changes, commits project edits and pushes `main`. It stops if GitHub has unmerged changes. It never force-pushes. GitHub Pages automatically rebuilds after a successful push.

The script is intentionally invoked when an update is ready; there is no background watcher or timed upload of unfinished work. You can ask Codex to modify the site, test it and push in one request.

Edit copy in `src/content.json`, external destinations in `src/site-config.json`, and shared templates in `scripts/build.py`. Keep `CNAME` and the configured page-level indexing settings. All 25 existing pages were explicitly opened by the owner on 22 December 2026. All tracked project changes are included in publishing; keep credentials and private files outside the project.

The custom-domain HTTPS certificate is managed separately by GitHub Pages. A successful push does not by itself prove that TLS provisioning has completed. Check Settings → Pages and the live site after deployment.
