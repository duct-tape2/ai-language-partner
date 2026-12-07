---
layout: page
title: 한국어 기여자 안내
---

# AI Language Partner에 첫 PR 보내기

`ai-language-partner`는 한국어권 일본어 학습자를 위한 local-first 일본어
회화 연습 앱입니다. Expo 모바일 앱, FastAPI 백엔드, 사전 검수된 dialogue
bank, 로컬 STT/TTS 흐름을 사용합니다.

Daily Talk의 핵심 대화 흐름은 런타임 LLM 호출에 의존하지 않습니다. 학습자
음성을 로컬로 인식하고, 검수된 dialogue-bank 문장과 매칭한 뒤, 로컬 TTS
또는 사전 준비된 음성 자산으로 응답하는 구조입니다.

## 처음 기여하기

로컬 음성 엔진, 생성 음성, private data, API key가 없어도 의미 있는 첫 PR을
보낼 수 있습니다.

시작 링크:

- [브라우저에서 데모 보기](../demo/)
- [한국어 기여자 모집](../community/CALL_FOR_CONTRIBUTORS_KO.html)
- [한국어 5분 첫 PR 가이드](../community/FIVE_MINUTE_FIRST_PR_KO.html)
- [Language review first PR kit](../community/LANGUAGE_REVIEW_FIRST_PR_KIT.html)
- [5분 첫 PR 가이드](../community/FIVE_MINUTE_FIRST_PR.html)
- [현재 가능한 starter issue 목록 - 예약/할당 이슈 제외](../community/STARTER_ISSUE_INDEX.html)
- [브라우저 편집 후보 목록 - 시작 전 현재 목록 확인](../community/NO_INSTALL_FIRST_PRS.html)
- [contributor landing](../community/CONTRIBUTOR_LANDING.html)
- [first PR walkthrough](../community/FIRST_PR_WALKTHROUGH.html)
- [installable demo release plan](../community/INSTALLABLE_DEMO_RELEASE_PLAN.html)
- [첫 PR help desk discussion](https://github.com/duct-tape2/ai-language-partner/discussions/53)
- [한국어 contributor interest form](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest_ko.yml)

## 추천 기여 분야

| 분야 | 좋은 첫 PR 예시 |
|---|---|
| 한국어 문서 | 설치 설명, 오류 해결 노트, 학습자용 설명 개선 |
| 일본어 자연스러움 검수 | 초급자에게 안전한 표현, 어조 일관성, 문화적 안전성 검수 |
| dialogue content | `story.json` 또는 `variants.csv`의 문장/번역 검수 |
| 모바일 접근성 | accessibility label, 터치 영역, 대비, 작은 화면 레이아웃 |
| FastAPI/OpenAPI 문서 | curl 예시, provider-status 설명, 로컬 STT/TTS 설정 노트 |
| 테스트/도구 | 작은 fixture test, repo check, CI에서 돌 수 있는 검증 스크립트 |

## 도움이 되는 첫 기여

학습자의 일본어 연습을 더 명확하고 안전하며 접근하기 쉽게 만들거나, 프로젝트를 더
쉽게 유지할 수 있게 하는 개선을 환영합니다. docs-only PR도 실제 학습자나 기여자의
경험을 좋게 만든다면 가치가 있습니다.

하나의 issue나 문제에 집중하고 PR 본문에서 링크해 주세요. 실행한 최소한의 check도
적으면 maintainer가 더 쉽게 리뷰할 수 있습니다.

## 일본어 문장 끝 조사(終助詞) 한국어 학습자 노트

초급자(N5~N4)가 가장 헷갈리기 쉬운 문장 끝 조사 4가지를 정리했습니다. 대화뱅크(`packs/*/variants.csv`) 검수나 학습자용 문서 작성 시 참고하세요.

### よ (요) — 정보 제공·권유·부드러운 명령

| 용법 | 한국어 뉘앙스 | 예시 |
|---|---|---|
| 새로운 정보 전달 | "~거든요 / ~해요(알려드림)" | これ、おいしいよ (이거 맛있어요/맛있거든요) |
| 권유·격려 | "~해요 / ~해보세요" | 行こうよ (가요/가자구요) |
| 부드러운 명령·주의 | "~하세요 / ~하지 마세요" | 早く寝よ (일찍 자요/자라구요) |

> **학습자 팁**: `よ`가 붙으면 "내가 아는 정보를 너에게 준다"는 느낌입니다. 상대가 모를 때 씁니다.

---

### ね (네) — 공감·확인·동의 구함

| 용법 | 한국어 뉘앙스 | 예시 |
|---|---|---|
| 공감·동감 | "~네요 / ~죠" | いい天気ね (날씨 좋네요/좋죠) |
| 확인·동의 구함 | "~죠? / ~지?" | 昨日来たね (어제 왔죠/왔지?) |
| 부드러운 마무리 | "~해요(같이)" | じゃあ、またね (그럼, 또 봐요/또 보자) |

> **학습자 팁**: `ね`는 "너도 그렇게 생각하지?"라며 상대 동의를 구할 때 씁니다. 억양이 오르면 확인, 내리면 공감.

---

### よね (요네) — 강한 확인·공동 지식 상기

| 용법 | 한국어 뉘앙스 | 예시 |
|---|---|---|
| 확인·동의 강하게 구함 | "~죠? / ~잖아요" | 明日休みよね (내일 쉬는 날이죠/쉬는 날잖아요) |
| 공동 지식 상기 | "~었죠 / ~잖아요" | ここ、東京よね (여긴 도쿄죠/도쿄잖아요) |

> **학습자 팁**: `よ`(정보 제공) + `ね`(동의 구함) 조합입니다. "내가 알리고, 너도 알잖아?"라는 뉘앙스라 **확신이 있을 때** 씁니다. 틀리면 실례가 될 수 있어요.

---

### かな (카나) — 자기 의문·불확실한 추측

| 용법 | 한국어 뉘앙스 | 예시 |
|---|---|---|
| 자기 혼잣말·의문 | "~을까? / ~려나?" | 明日は雨かな (내일 비 오려나/올까?) |
| 부드러운 요청·권유 | "~해줄래? / ~하면 좋겠다" | 手伝ってくれるかな (도와줄래/도와주면 좋겠다) |

> **학습자 팁**: `かな`는 **자신에게 묻는 말**입니다. 상대에게 직접 묻는 `か`(~까?)와 다릅니다. 정중한 상황에서는 `かしら`(여성어)나 `でしょうか`를 쓰세요.

---

## 자주 틀리는 포인트 요약

| 조사 | 핵심 의미 | 헷갈리기 쉬운 것 | 구별법 |
|---|---|---|---|
| `よ` | 정보 제공 | `ね`(공감) | 상대가 **모를 때** `よ`, **알 때** `ね` |
| `ね` | 공감·확인 | `よ네`(강한 확인) | 약한 공감은 `ね`, 확실한 확인은 `よね` |
| `よね` | 강한 확인 | `よ`(일방적 전달) | 상대도 **안다고 확신할 때만** `よね` |
| `かな` | 자기 의문 | `か`(직접 질문) | 상대에게 묻는 `か`, 스스로 묻는 `かな` |

---

## 무엇을 커밋하면 안 되나요?

다음은 Git에 넣지 마세요:

- 생성된 `.wav`, `.zip`, `.npy`, `.sqlite`, `.db`, `.bin`, screenshot 파일
- 로컬 speech engine 폴더
- private notes, handoff 파일, 개인 경로
- token, API key, secret, private dataset

공개 repo는 source-only로 유지합니다.
