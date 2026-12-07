# Contributor Landing

Welcome. This project is looking for small, useful public contributions from
language learners, Korean/Japanese reviewers, mobile accessibility reviewers,
FastAPI/API docs contributors, and test-minded developers.

You do not need local speech engines, private data, generated audio, or API
keys to make a useful first PR.

Start with the [public contributor page](https://duct-tape2.github.io/ai-language-partner/),
the [hosted web demo](https://duct-tape2.github.io/ai-language-partner/demo/),
the [한국어 guide](https://duct-tape2.github.io/ai-language-partner/ko/), the
[한국어 contributor call](CALL_FOR_CONTRIBUTORS_KO.html), the
[日本語 guide](https://duct-tape2.github.io/ai-language-partner/ja/), the
[日本語 contributor call](CALL_FOR_CONTRIBUTORS_JA.html), the
[contributor share kit](SHARE_KIT.html), the
[directory first PR fast lane](DIRECTORY_FIRST_PR.html), or the
[starter issue index](STARTER_ISSUE_INDEX.html) if you want a lane-by-lane list
of currently open tasks.

If you want to help make the project easier for non-contributors to try, see
the [installable demo release plan](INSTALLABLE_DEMO_RELEASE_PLAN.html).

For the lowest-friction route, use the
[five-minute first PR guide](FIVE_MINUTE_FIRST_PR.html). It links directly to
browser-editable issues and includes a PR body template.

If you came from an external good-first-issue directory, start with the
[directory first PR fast lane](DIRECTORY_FIRST_PR.html). It compresses the demo,
issue choice, `/claim`, and PR body steps into one page.

If you want to run tests without setting up your own machine, use the
[Codespaces first PR guide](CODESPACES_FIRST_PR.html).

Korean-speaking contributors can use the
[한국어 5분 첫 PR guide](FIVE_MINUTE_FIRST_PR_KO.html).

Japanese-speaking contributors can use the
[日本語 5分 first PR guide](FIVE_MINUTE_FIRST_PR_JA.html).

Language reviewers can use the
[language review first PR kit](LANGUAGE_REVIEW_FIRST_PR_KIT.html) for safe
JSON/CSV/TypeScript review boundaries and issue-specific starter routes.

If you are not sure which issue fits your skills or time budget, use the
[first issue matcher](FIRST_ISSUE_MATCHER.html).

For step-by-step issue-specific guidance, see the
[first PR recipes](FIRST_PR_RECIPES.html).

If you want to contribute without installing anything, start with the
[no-install first PR board](NO_INSTALL_FIRST_PRS.html). It links directly to
GitHub web-editor tasks for docs, Korean/Japanese review, and beginner dialogue
content.

## Pick Your Lane

| I can help with... | Start here | Good first outcome |
|---|---|---|
| Korean docs or learner notes | [Korean docs issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22+label%3Adocs) | Clearer setup or learner explanation |
| Japanese naturalness review | [Language-review issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3A%22language-review%22) | Beginner-safe wording and tone |
| Dialogue content review | [Content issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3Acontent) | Reviewed source text, no generated assets |
| Mobile accessibility | [Accessibility issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3Aaccessibility) | Better labels, touch targets, or layout |
| FastAPI/OpenAPI examples | [Backend docs issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3Abackend+label%3Adocs) | Clear examples or provider docs |
| Tests/tooling | [Tests issues](https://github.com/duct-tape2/ai-language-partner/issues?q=is%3Aissue+is%3Aopen+label%3Atests) | Focused repo, API, or fixture checks |

If you are not sure where to start, ask in the
[First PR help desk discussion](https://github.com/duct-tape2/ai-language-partner/discussions/53),
or open a
[contributor interest issue](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest.yml).
Korean-speaking contributors can use the
[한국어 contributor interest form](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest_ko.yml),
and Japanese-speaking contributors can use the
[日本語 contributor interest form](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest_ja.yml).

## Fastest First PR Path

1. Pick one issue from the table above.
2. Comment `/claim` on the issue if you want to avoid duplicate work; the repo
   will add the `claimed` label for maintainer triage.
3. Read the [first PR walkthrough](FIRST_PR_WALKTHROUGH.html).
4. Make one focused change.
5. Open a PR that links the issue and names the check you ran.

For docs or language review, the fastest path is the
[five-minute first PR guide](FIVE_MINUTE_FIRST_PR.html) or the
[no-install first PR board](NO_INSTALL_FIRST_PRS.html): pick a row, use the
direct edit link, and submit a focused browser-only PR.

For tests, backend docs, or mobile checks, use the
[Codespaces first PR guide](CODESPACES_FIRST_PR.html) if you do not want to
install Python, Node, or Expo locally.

If you need a maintainer to suggest a first issue, use the
[contributor interest form](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest.yml).

Docs-only and language-review PRs are welcome when they improve real learner or
contributor experience.

## What Not To Commit

Please do not commit:

- generated `.wav`, `.zip`, `.npy`, `.sqlite`, `.db`, `.bin`, or screenshot files
- local speech engine folders
- private notes, handoff files, or personal paths
- secrets, tokens, API keys, or private datasets

The repository intentionally keeps generated voice assets and local engines out
of Git.

## Project Rule

The Daily Talk path avoids runtime LLM/API calls. Learner audio is transcribed
locally, matched against reviewed dialogue-bank lines, and answered with local
TTS assets. Contributions should preserve that local-first design.

## Cultural Note Review Checklist

When editing culture notes (`apps/mobile/src/culture/cultureNotes.ts`), dialogue
variants (`packs/*/variants.csv`), or learner-facing documentation, use this
checklist to avoid stereotype-prone or context-insensitive wording.

### Before Submitting a PR

- [ ] **No universal generalizations** — Avoid "일본인은 모두 ~한다", "일본에서는 언제나 ~이다". Use "많은 일본인이", "일반적으로", "도쿄 등 대도시에서는" etc.
- [ ] **No "deception" framing for honne/tatemae** — Frame as social skill (conflict avoidance, relationship maintenance), not "위선" or "이중성".
- [ ] **Omotenashi ≠ servility** — Describe as "세심한 배려·상호 존중", not "종속적 서비스".
- [ ] **Gendered language not rigid** — Note "전통적으로 ~했으나 현대에는 연령·상황 따라 다양함".
- [ ] **Age hierarchy not absolute** — Clarify "직장에서는 입사 순서·직책 우선, 사적으론 나이 의식 안 할 수도 있음".
- [ ] **Gift obligation not burden** — "답례는 절반~3분의 1(半返し) 기준, 금액보다 마음(気持ち) 중시".
- [ ] **Tattoo ban context + change** — Mention historical yakuza association AND recent changes (방수 스티커, 개인탕, 타투 친화 시설).
- [ ] **Food slurp = positive (noodles only)** — "면류 한정, 맛있게 먹는 긍정 신호" (밥·반찬은 해당 안 됨).
- [ ] **Nomikai changing** — "전통적 팀 결속 자리이나, 알코올 하라스먼트 방지·1차만 참석 등 선택권 보장 추세".
- [ ] **Regional differences explicit** — "도쿄(동일본) vs 오사카(서일본) 대비" for escalator, dialect, food culture.

### Reference

See `apps/mobile/src/culture/cultureNotes.ts` → `CULTURAL_SAFETY_EXAMPLES` for 10
detailed problematic → safer rewrite pairs.

## What Makes a Contribution Useful

Choose a focused issue that improves the learner experience or makes the
project easier to sustain. Clear Korean/Japanese explanations, beginner-safe
dialogue review, accessibility fixes, API examples, and focused tests all make
a real difference. Link the issue in your PR and name the smallest relevant
check you ran.

For a transparent explanation of human review, authorship, duplicate identity
handling, and optional program eligibility, read the
[review and eligibility policy](PR_REVIEW_AND_COUNTING_POLICY.html).
