# Release Policy

AI Language Partner currently publishes source from `main` and may publish
clearly labeled preview artifacts for contributor testing. It does not yet have
a stable end-user release.

## Version Identifiers

- Stable user-facing releases will use Semantic Versioning tags in the form
  `vMAJOR.MINOR.PATCH`.
- Contributor previews may use descriptive, date-based tags such as
  `demo-web-YYYY-MM-DD`. They must be marked as prereleases and must not be
  described as stable or app-store-ready builds.
- Every public artifact must identify the exact source commit used to build it.

## Release Requirements

Every public release or preview must include:

1. A Git tag that uniquely identifies the source.
2. Human-written GitHub release notes describing user-visible changes and
   upgrade or compatibility impact.
3. The verification commands and results relevant to the artifact.
4. A clear support statement, including whether the artifact is a preview.
5. Checksums for downloadable generated artifacts.
6. A list of fixed publicly known runtime vulnerabilities that already have a
   CVE or equivalent identifier, or an explicit statement that the release
   fixes none.

Before publishing, the maintainer must review open code-scanning and dependency
alerts. A release must not knowingly ship an unaddressed critical vulnerability.
Any accepted medium or high risk must be documented with its impact and
mitigation instead of being silently omitted.

## Current Preview

[`demo-web-2026-07-09`](https://github.com/duct-tape2/ai-language-partner/releases/tag/demo-web-2026-07-09)
is an Expo web snapshot for contributors and directory reviewers. It is a
prerelease, identifies its source commit, records verification results, and
publishes a SHA-256 checksum. Its release notes state that it does not claim to
fix a CVE-assigned runtime vulnerability. It is not a supported production
release.

## Release Notes And Security

Release notes are maintained on the corresponding GitHub Release page. Security
reporting, response targets, and disclosure guidance are documented in
[`SECURITY.md`](SECURITY.md).

## Checklist: Source Release Versus Generated Voice Asset Release

Dialogue packs ship in two layers that are released separately: the
reviewable sources in Git, and the generated assets built from them (the
`audio/*.wav` files each `manifest.json` references, plus preview bundles
such as the web demo). Keep the two lists apart; a generated-asset release
always names the source release it was built from.

### Source release (reviewed by hand)

- [ ] `packs/*/*/story.json`, `manifest.json` and `variants.csv` pass
      `python scripts/verify_dialogue_pack_sources.py` on the release commit.
- [ ] Persona, pack version, topics and levels agree across the three source
      files, and the manifest counts match the actual content.
- [ ] `packVersion` was bumped when any source line changed, so every
      generated asset can be traced to one pack version.
- [ ] The Git tag points at the exact reviewed commit and the release notes
      list the packs whose sources changed.

### Generated voice asset release (built from a named source release)

- [ ] Assets were generated from one commit named in the release notes; no
      asset is published from an untagged working tree.
- [ ] The manifest's audio entries match the files actually shipped (count
      and paths).
- [ ] Every downloadable asset carries a SHA-256 checksum, per the release
      requirements above.
- [ ] Preview-only assets are marked as prereleases and never described as
      stable or app-store-ready builds.
- [ ] If the sources changed after generation, the assets were regenerated
      before publishing instead of being patched by hand.

