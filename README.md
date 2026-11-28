<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Xami · Retrofuturist. I build old sci-fi style tools for my own daily use. Retro terminal outside, modern tech inside." src="assets/banner-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="活動: 過去1年のコントリビューション数、連続日数、直近30日の棒、公開リポジトリの言語の割合" src="assets/stats-light.svg" width="100%">
</picture>

## 公開しているもの

[**Kodou-ui**](https://github.com/k-aoshima/kodou-ui) は、エンジニアの道具のための UI・UX デザインシステムです。等幅の格子・罫線の枠・反転表示を残したまま、手応えと読みやすさを今の水準にします。Web と SwiftUI・AppKit の両方に 36 の部品があります。

[紹介ページ](https://k-aoshima.github.io/kodou-ui/) ・ [見本帳](https://k-aoshima.github.io/kodou-ui/catalog/)

[**Raiden**](https://github.com/k-aoshima/raiden) は、時期・種類・入手元の手がかりと「#」の絞り込みで、アプリとファイルを探して開く Mac のランチャーです。

## 作っているもの

まだ公開していない、自分の Mac で毎日使っているアプリです。

| 名前 | 中身 |
|---|---|
| Andon | Claude とローカル LLM のセッションとメモリを見て、止める・外すを決める Mac アプリ |
| Knobby | 押している間だけ話す音声入力と、声での Mac 操作 |
| docx-studio | Word 互換の .docx ビューア / エディタ |

## 書いたもの

[Zenn](https://zenn.dev/bmexami) に、作りながら分かったことを書いています。

- [貧乏人はメモリとセッションを管理する](https://zenn.dev/bmexami/articles/db71a4d84c6573)
- [AliExpress で買った丸いノブを、自分だけの AI デバイスにしてみた](https://zenn.dev/bmexami/articles/knobby-esp32-round-knob)
- [ローカルLLMをデスゲームに参加させてみた](https://zenn.dev/bmexami/articles/local-llm-death-game)
- [【備忘録】UI の勉強メモ1　人はどう画面を見るか](https://zenn.dev/bmexami/articles/ui-handbook-01)

## 開発環境

| 種類 | 使っているもの |
|---|---|
| エージェント | Claude Code |
| ローカル LLM | LM Studio · Gemma 4 12B · Qwen 3.5 9B |
| Mac アプリ | Swift / SwiftUI · AppKit（swiftc でビルド） |
| Web | TypeScript · Python |
| 機器 | ESP32-S3 |
| 3D | Blender |
| ターミナル | Ghostty |
