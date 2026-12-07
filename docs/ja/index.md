---
layout: page
title: 日本語コントリビューター向け案内
---

# AI Language Partner に最初の PR を送る

`ai-language-partner` は、韓国語話者向けの local-first 日本語会話練習アプリです。
Expo モバイルアプリ、FastAPI バックエンド、レビュー済みの dialogue bank、
ローカル STT/TTS の流れを使います。

Daily Talk の中心的な会話フローでは、実行時の LLM 呼び出しに依存しません。
学習者の音声をローカルで認識し、レビュー済みの dialogue-bank 文と照合し、
ローカル TTS または事前準備された音声アセットで応答する設計です。

## 最初の貢献

ローカル音声エンジン、生成音声、private data、API key がなくても、有用な
最初の PR を送れます。

開始リンク:

- [ブラウザでデモを見る](../demo/)
- [日本語 5分 first PR](../community/FIVE_MINUTE_FIRST_PR_JA.html)
- [日本語 contributor call](../community/CALL_FOR_CONTRIBUTORS_JA.html)
- [Language review first PR kit](../community/LANGUAGE_REVIEW_FIRST_PR_KIT.html)
- [5分で始める最初の PR](../community/FIVE_MINUTE_FIRST_PR.html)
- [現在利用できる starter issue 一覧 - 予約済み・担当済みを除外](../community/STARTER_ISSUE_INDEX.html)
- [ブラウザ編集候補一覧 - 開始前に現在の一覧を確認](../community/NO_INSTALL_FIRST_PRS.html)
- [contributor landing](../community/CONTRIBUTOR_LANDING.html)
- [first PR walkthrough](../community/FIRST_PR_WALKTHROUGH.html)
- [installable demo release plan](../community/INSTALLABLE_DEMO_RELEASE_PLAN.html)
- [First PR help desk discussion](https://github.com/duct-tape2/ai-language-partner/discussions/53)
- [日本語 contributor interest form](https://github.com/duct-tape2/ai-language-partner/issues/new?template=contributor_interest_ja.yml)

## おすすめの貢献分野

| 分野 | よい最初の PR の例 |
|---|---|
| 日本語の自然さレビュー | 初級者に安全な表現、トーンの一貫性、文化的安全性の確認 |
| 韓国語/日本語ドキュメント | セットアップ説明、用語集、学習者向け説明の改善 |
| dialogue content | `story.json` や `variants.csv` の文・翻訳レビュー |
| モバイルアクセシビリティ | accessibility label、タップ領域、コントラスト、小さい画面の layout |
| FastAPI/OpenAPI docs | curl 例、provider-status 説明、ローカル STT/TTS 設定ノート |
| テスト/ツール | 小さな fixture test、repo check、CI で動く検証スクリプト |

## 役に立つ最初の貢献

学習者の日本語練習を分かりやすく、安全に、使いやすくする変更や、プロジェクトを
維持しやすくする改善を歓迎します。docs-only PR でも、実際の学習者または
コントリビューターの体験を良くするものは価値があります。

1 つの issue または課題に集中し、PR 本文でリンクしてください。実行した最小限の
check も書くと、maintainer がレビューしやすくなります。

## なぜ実行時に LLM を呼ばないのか（設計の背景）

Daily Talk では、学習者の発話に対する応答を生成するために、リクエストの流れの
中で LLM や外部の生成系 API を呼び出しません。これは誤解されやすい点なので、
この設計を選んだ理由を費用的・技術的な観点から中立にまとめます。

### コスト

- 外部 LLM API を会話のたびに呼ぶ方式は、利用者数に比例して費用が増えます。
- このプロジェクトでは、応答文を事前に作成して `packs/` の dialogue bank として
  固定ファイルに保存します。生成コストは開発時に 1 回だけ支払われ、実行時の
  1 ターンあたりの限界費用はほぼゼロ（ローカル STT と文字列照合のみ）です。

### プライバシーとデータ流通

- 音声認識はローカル（whisper.cpp）で行われ、録音データは外部に送信されません。
- 発話テキストの照合もバックエンド内で完結し、応答は事前合成済みのローカル音声
  アセットで返します。学習者の音声やテキストが外部のモデル事業者に渡る経路が
  ありません。
- トレードオフとして、応答のバリエーションは bank に取り込まれた範囲に限られます。
  学習者が予期しない言い回しをした場合は、match/confirm/fallback の 3 段階の
  照合で丁寧に扱い、`/v1/dialogue/unmatched` に記録された発話を次回の bank
  改善に反映します。

### レイテンシと安定性

- 1 ターンは「ローカル音声認識 → 文字列照合 → ローカル音声の再生」で構成され、
  モデル事業者へのネットワーク往復がないため、応答は速く、予測可能です。
- プロンプトの調整・モデルのバージョン差・提供事業者の障害といった、実行時
  生成に固有の不確実性が会話の経路に存在しません。

### 品質管理

- 応答文はすべて人間のレビューを経てから ship されるため、ハルシネーションは
  構造的に発生せず、初心者にとって安全な表現にそろえられます。
- これは機械的に検証可能な主張として、`manifest.json` の
  `runtimeLlmCalls: false` と、`DialogueMatcher.describe()` の
  `runtimeLlmCalls: false` に記録されています。

### 明示的なトレードオフ

この設計は万能ではありません。応答の自由度は事前作成された bank の範囲に限定
され、まったく新しい話題への即応はできません。自由な会話そのものを狙う場合には
実行時生成のほうが適しています。このプロジェクトは「初心者が安全に、安価に、
どこでも練習を続けられること」を優先し、そのために実行時の自由度を手放す
選択をしています。レガシーの `POST /v1/conversations/{id}/turns`
（コーチング面）のみ、オプトインで OpenAI 互換アダプターを使用できますが、
これも Daily Talk の dialogue-bank 経路には含まれません。

設計全体の詳細は [ARCHITECTURE.md](../ARCHITECTURE.md) を参照してください。

## コミットしないもの

以下は Git に入れないでください:

- 生成された `.wav`, `.zip`, `.npy`, `.sqlite`, `.db`, `.bin`, screenshot files
- ローカル speech engine folder
- private notes, handoff files, 個人パス
- token, API key, secret, private dataset

公開 repo は source-only として維持します。
