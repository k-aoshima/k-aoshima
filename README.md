```text
~ % whoami
Xami

~ % cat about.txt
エンジニアが毎日使う道具と、その UI を作っています。
見た目は CLI/TUI の懐かしい形、中身は今の質。
大事にしているのは、操作するよろこびと機械との対話です。
```

## 公開しているもの

```text
NAME        KIND              DESCRIPTION
kodou-ui    design system     エンジニアの道具のための UI・UX デザインシステム
```

- [**Kodou-ui**](https://github.com/k-aoshima/kodou-ui): 等幅の格子・罫線の枠・反転表示を残したまま、手応えと読みやすさを今の水準にする部品とスキル。Web と SwiftUI・AppKit の両方に 36 の部品があります。[紹介ページ](https://k-aoshima.github.io/kodou-ui/) ・ [見本帳](https://k-aoshima.github.io/kodou-ui/catalog/)

## 作っているもの

まだ公開していない、自分の Mac で毎日使っている道具です。

```text
NAME          KIND        DESCRIPTION
andon         macOS app   Claude とローカル LLM のセッション・メモリ・使用量を見て、止める・外すを決める
raiden        macOS app   時期・種類・入手元の手がかりと「#」の絞り込みで、アプリとファイルを探して開くランチャー
knobby        macOS app   押している間だけ話すローカル音声入力と、声での Mac 操作
docx-studio   desktop     Word 互換の .docx ビューア / エディタ
kobako        research    白い箱の中で、ローカル LLM のキャラが自分で考えて動く試験場
```

## 書いたもの

[Zenn](https://zenn.dev/bmexami) に、作りながら分かったことを書いています。

- [貧乏人はメモリとセッションを管理する](https://zenn.dev/bmexami/articles/db71a4d84c6573)
- [AliExpress で買った丸いノブを、自分だけの AI デバイスにしてみた](https://zenn.dev/bmexami/articles/knobby-esp32-round-knob)
- [ローカルLLMをデスゲームに参加させてみた](https://zenn.dev/bmexami/articles/local-llm-death-game)
- [【備忘録】UI の勉強メモ1　人はどう画面を見るか](https://zenn.dev/bmexami/articles/ui-handbook-01)

## 開発環境

```text
agent      Claude Code（設計と実装の相棒）
local llm  LM Studio · Gemma 4 12B · Qwen 3.5 9B（要約・判定・キャラの思考）
mac app    Swift / SwiftUI · AppKit（Xcode なし、swiftc でビルド）
web        TypeScript · Python
device     ESP32-S3（丸いノブの操作盤）
3d         Blender（アイコンや絵の下地）
terminal   Ghostty
os         macOS
```
