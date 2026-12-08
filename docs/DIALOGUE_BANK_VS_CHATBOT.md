# Dialogue Bank vs. Chatbot Tutor

Two common ways to run conversation practice in a language-learning app are a
**pre-authored dialogue bank** (every persona line is written, reviewed, and
synthesized ahead of time) and a **runtime LLM chatbot tutor** (a model
generates each reply as the learner speaks). This page compares the two
approaches neutrally; each is a reasonable trade-off, and neither is presented
as the universally right choice.

## At a glance

| Aspect | Pre-authored dialogue bank | Runtime LLM chatbot tutor |
| --- | --- | --- |
| Where replies come from | Lines authored and reviewed before learners ever see them | A model composes text for every turn |
| Reply latency | A local match plus pre-synthesized audio; typically sub-second | Depends on the model size, the provider, and the network |
| Cost per turn | None at runtime; synthesis happens once per line | Tokens billed per turn, or a subscription |
| Quality control | Review happens before publication, so learners only see checked lines | Quality is managed after the fact, with moderation and evaluation |
| Voice consistency | One fixed voice per persona, recorded once | Speech is synthesized per turn, or replies stay text-only |
| What can be said | What the current scene offers; suggested-reply chips guide beginners | Open-ended; learners can take any topic anywhere |
| Typical failure mode | No candidate matches the recording, so the scene offers a guided retry | Hallucinated content, tone drift, or prompt misuse |
| Offline use | Works with local STT/TTS and the bundled bank | Needs access to a model API |
| Beginner scaffolding | The scene lists what you can say next | Learners must formulate everything themselves |
| Curriculum alignment | Scenarios map to topics and JLPT levels up front | Alignment depends entirely on prompting |
| Learner speech | Stays on-device or on the self-hosted server | Is sent to the model provider for every turn |

## Where each approach fits

A dialogue bank suits learners who want **predictable, reviewable practice**:
beginners who benefit from suggested replies, classroom settings with limited
or no connectivity, and products that must keep per-user cost at zero while
scaling. Its limitation is breadth — the conversation only covers the scenes
that were authored.

A chatbot tutor suits **open-ended practice**: advanced learners who want to
wander off-script, topics that change faster than content can be authored, and
text-first learners who type more than they speak. Its costs are per turn, and
quality depends on the model and the guardrails around it.

## How this project narrows the dialogue bank's gap

The coverage limitation is the honest price of a dialogue bank, and the
project works on it rather than around it:

- **Persona × topic × level** packs (haruka, ren, yui) keep the bank growing in
  structured, reviewable units.
- **Suggested-reply chips** show what can be said in the current scene, so the
  narrower surface stays navigable instead of frustrating.
- **FSRS review cards, JLPT-aligned courses, and 30+ practice screens** give
  learners structured work outside free conversation.
- The **runtime stays a thin STT + match layer**, so adding bank content does
  not add runtime cost.

## Summary

The two approaches trade breadth for control. A dialogue bank gives up
open-ended conversation and gains reviewable content, fixed native audio, no
runtime cost, and offline use. A chatbot tutor gives up that control and gains
unlimited topics. This project chose the dialogue bank for beginner-safe
Japanese practice; learners who need open conversation can still combine both
kinds of tools.
