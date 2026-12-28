# Contributing

Thanks for helping improve this list. Quality over quantity: a short list of
resources that actually work beats a long list of dead links.

## Entry format

One resource per pull request, in alphabetical order within its category:

```markdown
- [Name](https://canonical-url) — One-line, honest description of what it is.
```

- Link to the canonical project page (official repo, dataset page, or journal
  homepage), not a blog post, mirror, or affiliate/shortened URL.
- Describe what the resource *is*, not marketing claims. No star counts,
  accuracy numbers, or superlatives ("best", "state of the art") unless they
  come from a peer-reviewed source you cite in the PR description.
- Keep the description to one line and end it with a period.

## Quality bar

- The link must resolve and the project must be real and maintained, or a
  well-known archival resource (e.g. a classic dataset) that is still useful.
- Datasets must state their access terms; note if registration or a data-use
  agreement is required.
- No self-promotion spam: if you are adding your own project, say so in the
  PR, explain why it belongs next to the existing entries, and expect extra
  scrutiny. Commercial products without a free/research tier do not belong.
- No duplicates. Check whether the resource is already listed under another
  category before adding it.
- Nothing that presents a research prototype as a clinically validated or
  regulator-approved medical device.

## Before opening a PR

Run the offline checker (also run in CI):

```bash
python tools/check_links.py README.md
python -m pytest -q
```

## Code of conduct

Be respectful and constructive. Harassment, spam, and bad-faith edits will be
removed. Maintainers may close PRs that do not meet the quality bar above.
