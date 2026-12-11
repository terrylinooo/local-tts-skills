# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 与 Codex skill，从 11 款开源模型中，按你的语言、声音克隆或声音设计需求、许可证和硬件，挑选并安装合适的本地文字转语音 skill。

## 功能

- 按语言、内置声音、声音克隆、声音设计、许可证和 macOS 支持，比较 11 款本地 TTS 模型。
- 根据你的语言、硬件和用途，推荐一到两款模型。
- 你同意安装计划后，为 Claude Code 或 Codex 安装选定的 skill。

## 安装

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

也可以直接让 agent 帮你安装。

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

只给单个项目用的话，clone 到 `.claude/skills/local-tts-skills` 或 `.agents/skills/local-tts-skills`。看不到 skill 时，重启 agent。

需要 Python 3.9+ 和 git。各模型的 skill 会自行安装运行环境和模型。

## 使用

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex**（或用 `/skills` 选择 skill）

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### 或者直接说

```text
哪款本地 TTS 模型能克隆我的声音，用在要卖的游戏里？
我要在 Intel 笔记本上离线生成越南语旁白
安装一个能用文字描述设计声音的 TTS skill
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 显示操作系统、GPU 和已安装的 TTS skill。 |
| `list` | 打印对比表。 |
| `pick` | 按 `--lang`、`--clone`、`--design`、`--builtin`、`--commercial`、`--os` 和 `--gpu` 给模型排序。 |
| `install` | 显示 `git clone` 计划，加上 `--yes` 才会执行。 |

在终端运行：

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## 模型

| Repo | 模型 | 语言 | 克隆 | 设计 | 商用 | macOS | 实测文章 |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | 有条件 | ✓ | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh（台湾普通话） | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | 有条件 | ✓ | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | 否 | ✓ | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

商用条件：Fish Audio Drama 3 年收入低于 50 万美元可免费商用，提供 TTS 托管服务需另签协议。IndexTTS-2.5 月活跃用户超过 1 亿或年收入超过 10 亿元人民币时需另行获得授权。OmniVoice 权重为 CC-BY-NC，仅限非商业用途。

## 对比文章

- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)

## 许可证

- Skill：[MIT](../LICENSE)。
- 每款模型各有许可证，请见上表和各 repo 的许可证摘要。

## 作者的更多内容

[AI 工具与游戏开发文章](https://terryl.in/zh-cn/blog)，提供 15 种语言。
