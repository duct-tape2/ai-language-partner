# Maintainer Review Checklist

A pre-merge checklist for reviewed external pull requests. Every item points
at the file or workflow that enforces it, so a review can walk this list
top-to-bottom on any counted contribution.

---

## 1. Scope and attribution

- [ ] The PR links exactly **one accepted issue** (`Closes #NNN`) from the
      issue tracker — the claim comment came before the work (#317).
- [ ] The branch was cut from **latest `main`**: the diff carries only the
      issue's commits, no bundled changes from other feature branches.
- [ ] The contributor is credited — the Sync Contributors workflow updates
      `README.md` / `CONTRIBUTORS.md` on merge; verify the author shows up in
      the PR's commit history.
- [ ] The change is placed where the repo map says it belongs
      (`apps/mobile`, `apps/api`, `packs/`, `scripts/`) — see
      [ARCHITECTURE.md](../ARCHITECTURE.md).

## 2. Gates that must be green

- [ ] **Mobile verify** — `cd apps/mobile && npm run verify`: TypeScript
      compiles and the frontend regression guards pass. The guards include
      the accessibility-label scan (#48) and the Voice Gallery narrow-screen
      pin (#39) — a red guard is usually the real bug, not the test.
- [ ] **Backend contract suite** — `cd apps/api && python -m pytest` (mock
      mode; no speech engines or API keys needed).
- [ ] **Docker smoke** — the `API Docker Smoke` workflow validates the
      container path when the PR touches backend packaging.
- [ ] **Secret/binary scan** — generated and private assets are not tracked
      (see `docs/CLAUDE_FOR_OSS_APPLICATION.md`).

## 3. Content quality for counted PRs

- [ ] Learner-facing strings go through **`STRINGS`** in `apps/mobile/src/i18n`
      — hardcoded Korean labels are exactly what the regression guards fail
      on, so a green verify means the convention held.
- [ ] Korean and Japanese copy matches the tone of neighboring strings
      (반말/존댓말 register, Japanese です/ます) — reviewer reads the rendered
      screen, not just the diff.
- [ ] Dialogue-pack changes (`packs/`) pass the pack-source validation
      (`scripts/test_verify_dialogue_pack_sources.py`) and keep the pack
      schema intact.
- [ ] Documentation PRs keep relative links current —
      `scripts/test-readme-commands.py` covers the README's commands.

## 4. Reviewer mechanics

- [ ] Small diffs land first: ask for a split when a PR carries two ideas.
- [ ] Request changes with concrete `file:line` fixes; a vague "please
      improve" costs a round trip for both sides.
- [ ] Re-review after the contributor pushes — resolve threads that were
      addressed, keep open the ones that were not.
- [ ] Squash-merge so one counted contribution maps to one commit, and the
      Contributors sync attributes it cleanly.

---

## Related

- [CONTRIBUTING.md](../../CONTRIBUTING.md) — the contribution process (repo root).
