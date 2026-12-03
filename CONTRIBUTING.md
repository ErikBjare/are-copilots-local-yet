# Contributing

Edit [`data/data.yaml`](https://github.com/ErikBjare/are-copilots-local-yet/edit/master/data/data.yaml) and open a PR. That is usually all there is to it: `README.md` is generated from it, so never edit that file.

## What belongs here

- Coding assistants, agents, runtimes and models that **can run locally or self-hosted**. Cloud-only tools are listed only where they give context, like GitHub Copilot and Cursor.
- **Old, abandoned and archived projects are welcome.** They are part of the history and are never removed for being old.

## An entry

```yaml
  - name: "Tabby"
    link: "https://github.com/TabbyML/tabby"
    released: "2023-09-30"
    editors: [vscode, vim, jetbrains]
    notes: "Self-hosted completion server with editor extensions"
```

Put it in the section that fits: `completion`, `editor-agent`, `ide`, `cli-agent`, `autonomous`, `chat`, `runtime`, `other`, `models` or `datasets`. All fields are described in [`data/schema.json`](data/schema.json).

- `link`: the repository (or Hugging Face page), no trailing slash.
- `released`: the first public release, as `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. Link your source in the PR. If there was no release, use the repository creation date. Leave it out rather than guess.
- `notes`: one short, factual line. No pitch, no pipes.
- Don't write stars or last activity. They are fetched every week.
- `status` is computed: *archived* if the repository is, *abandoned* after 12 months without a push, *maintained-slowly* after 4. If that is wrong (a dead project with bot commits, a closed-source product with an idle issue tracker), set `status` and say why in `status_note`.
- `superseded_by`: the name of another entry, when the project's own authors point to it.

## Checks

```sh
pip install -r requirements.txt
make check                          # what CI runs: schema, links, dates, tests
python3 scripts/generate_readme.py  # optional: preview; don't commit README.md
```

On a PR, the job summary of the `Test` workflow says whether it is data-only and shows which README rows it changes. Data-only PRs with green checks are quick to merge.
