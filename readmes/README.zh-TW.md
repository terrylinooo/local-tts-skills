# local-tts-skills

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，從 11 款開源模型中，依你的語言、聲音克隆或聲音設計需求、授權與硬體，挑出並安裝合適的本機文字轉語音 skill。

## 功能

- 依語言、內建聲音、聲音克隆、聲音設計、授權與 macOS 支援，比較 11 款本機 TTS 模型。
- 依你的語言、硬體與用途，推薦一到兩款模型。
- 你同意安裝計畫後，替 Claude Code 或 Codex 安裝選好的 skill。

## 安裝

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

也可以直接請 agent 幫你安裝。

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

只給單一專案用的話，clone 到 `.claude/skills/local-tts-skills` 或 `.agents/skills/local-tts-skills`。看不到 skill 時，重新啟動 agent。

需要 Python 3.9+ 與 git。各模型的 skill 會自行安裝執行環境與模型。

## 使用

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex**（或用 `/skills` 選擇 skill）

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### 或直接用說的

```text
哪一款本機 TTS 模型可以克隆我的聲音，用在要販售的遊戲裡？
我要在 Intel 筆電上離線產生越南語旁白
安裝一個可以用文字描述設計聲音的 TTS skill
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 顯示作業系統、GPU 與已安裝的 TTS skill。 |
| `list` | 印出比較表。 |
| `pick` | 依 `--lang`、`--clone`、`--design`、`--builtin`、`--commercial`、`--os` 與 `--gpu` 排序模型。 |
| `install` | 顯示 `git clone` 計畫，加上 `--yes` 才會執行。 |

在終端機執行：

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## 模型

| Repo | 模型 | 語言 | 克隆 | 設計 | 商用 | macOS | 實測文章 |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | 有條件 | ✓ | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh（台灣華語） | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | 有條件 | ✓ | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | 否 | ✓ | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

商用條件：Fish Audio Drama 3 年營收低於 50 萬美元可免費商用，提供 TTS 託管服務需另簽協議。IndexTTS-2.5 每月活躍使用者超過 1 億或年營收超過 10 億人民幣時需另取得授權。OmniVoice 權重為 CC-BY-NC，僅限非商業用途。

## 比較文章

- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)

## 授權

- Skill：[MIT](../LICENSE)。
- 每款模型各有授權，請見上表與各 repo 的授權摘要。

## 作者的其他內容

[AI 工具與遊戲開發文章](https://terryl.in/zh-tw/blog)，提供 15 種語言。
