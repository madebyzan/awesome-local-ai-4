# Contributing to Awesome Local AI

Thanks for helping people run AI on their own hardware. This list stays useful by staying small and honest, so please read the rules before opening a pull request.

## Inclusion rules

A project can be added when **all** of these are true:

1. **It runs locally.** The core feature works on a normal PC, laptop or Mac without sending your data to someone else's server. (Tools that *optionally* use cloud APIs are fine if local models are a first-class option.)
2. **It is actively maintained.** A commit or release in the last 12 months, and not archived. (For models, the weights on Hugging Face are what count.)
3. **It is useful to normal people or everyday developers,** not only to research labs with data-centre GPUs.
4. **It is open source**, or it is free to use and widely relied on (closed-source apps such as LM Studio are allowed, and labelled as not open source).
5. **It has real documentation**: a README that explains how to install and use it.
6. **Models** must have downloadable weights on Hugging Face (preferably GGUF), a stated licence, and fit the section (the low-VRAM section is for models that run on 8-12 GB cards or 16 GB Macs).

We remove entries that become archived, unmaintained for over a year, or misleading.

Not accepted: paid or sponsored placements, affiliate links, link shorteners, projects that collect user data without saying so, and anything you are only adding to promote yourself. If you maintain the project, that's fine, but please say so in the pull request.

## Format

```markdown
- [Project name](https://link) - One honest sentence: what it does and who it's for.
```

- One line per entry, a capitalised description that ends with a full stop.
- Say what it **does**, not how amazing it is. No "best", "revolutionary" or emoji.
- Mention the catch if there is an important one (needs a big GPU, NVIDIA only, slower, not open source).
- Keep entries in **alphabetical order** within each section (except the models, hardware guides and learn sections, which are ordered for beginners).
- Link to the project's main repository or official site, not a fork, a blog post or a video.

CI checks the format, ordering and duplicates (`python3 scripts/check_format.py README.md`) and every link (weekly, and on every pull request).

## How to suggest something

- **Pull request:** add your line in the right section and explain in the description why it meets the rules above.
- **Issue:** if you'd rather not edit the file, open a [suggestion](https://github.com/samedayai/awesome-local-ai/issues/new?template=suggestion.yml).
- **Broken link or wrong description?** Open a [correction](https://github.com/samedayai/awesome-local-ai/issues/new?template=data_correction.yml) or fix it in a pull request.

One project per pull request makes review faster.

By contributing you agree that your contributions are licensed under the MIT licence and that you will follow our [Code of Conduct](CODE_OF_CONDUCT.md).
