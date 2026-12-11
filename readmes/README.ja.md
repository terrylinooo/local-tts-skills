# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

11 種類のオープンソースモデルから、言語、ボイスクローンや音声デザインの要否、ライセンス、ハードウェアに合うローカル音声合成 skill を選んでインストールする、非公式の Claude Code / Codex 用 skill です。

## できること

- 11 種類のローカル TTS モデルを、言語、内蔵音声、ボイスクローン、音声デザイン、ライセンス、macOS 対応で比較します。
- 言語、ハードウェア、用途に合うモデルを 1〜2 種類すすめます。
- インストール計画を承認すると、選んだ skill を Claude Code または Codex に入れます。

## インストール

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

エージェントにインストールを頼むこともできます。

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

特定のプロジェクトだけで使う場合は `.claude/skills/local-tts-skills` または `.agents/skills/local-tts-skills` に clone します。skill が表示されないときはエージェントを再起動してください。

Python 3.9 以上と git が必要です。実行環境とモデルは各モデルの skill がセットアップします。

## 使い方

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex**（または `/skills` で skill を選択）

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### 話しかけるだけでも OK

```text
販売するゲームで自分の声をクローンできるローカル TTS モデルはどれ？
Intel のノート PC でベトナム語のナレーションをオフラインで作りたい
文章で声をデザインできる TTS skill をインストールして
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | OS、GPU、インストール済みの TTS skill を表示します。 |
| `list` | 比較表を表示します。 |
| `pick` | `--lang`、`--clone`、`--design`、`--builtin`、`--commercial`、`--os`、`--gpu` でモデルを順位付けします。 |
| `install` | `git clone` の計画を表示します。`--yes` で実行します。 |

ターミナルから実行する場合：

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## モデル

| リポジトリ | モデル | 言語 | クローン | デザイン | 商用 | macOS | 実測記事 |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | 条件付き | ✓ | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh（台湾華語） | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | 条件付き | ✓ | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | 不可 | ✓ | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

商用の条件：Fish Audio Drama 3 は年間売上 50 万米ドル未満なら無料で、TTS をホスティングするサービスには別途契約が必要です。IndexTTS-2.5 は月間アクティブユーザー 1 億人超または年間売上 10 億人民元超で別途ライセンスが必要です。OmniVoice の重みは CC-BY-NC で、非商用に限られます。

## 比較記事

- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)

## ライセンス

- Skill：[MIT](../LICENSE)。
- モデルごとにライセンスが異なります。上の表と各リポジトリのライセンス概要を参照してください。

## 作者のほかの記事

[AI ツールとゲーム開発の記事](https://terryl.in/ja/blog)を 15 言語で公開しています。
