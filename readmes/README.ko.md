# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

11개 오픈소스 모델 중에서 언어, 음성 클론이나 음성 디자인 필요 여부, 라이선스, 하드웨어에 맞는 로컬 TTS skill을 골라 설치해 주는 비공식 Claude Code·Codex skill입니다.

## 기능

- 11개 로컬 TTS 모델을 언어, 내장 음성, 음성 클론, 음성 디자인, 라이선스, macOS 지원으로 비교합니다.
- 언어, 하드웨어, 용도에 맞는 모델을 한두 개 추천합니다.
- 설치 계획을 승인하면 선택한 skill을 Claude Code 또는 Codex에 설치합니다.

## 설치

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

에이전트에게 설치를 맡길 수도 있습니다.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

한 프로젝트에서만 쓰려면 `.claude/skills/local-tts-skills` 또는 `.agents/skills/local-tts-skills`에 clone하세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

Python 3.9 이상과 git이 필요합니다. 실행 환경과 모델은 각 모델 skill이 설정합니다.

## 사용법

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (또는 `/skills`에서 skill 선택)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### 그냥 말로 해도 됩니다

```text
판매할 게임에 쓸 내 목소리를 클론할 수 있는 로컬 TTS 모델은?
Intel 노트북에서 베트남어 내레이션을 오프라인으로 만들고 싶어
설명으로 목소리를 디자인할 수 있는 TTS skill을 설치해 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | OS, GPU, 설치된 TTS skill을 보여 줍니다. |
| `list` | 비교표를 출력합니다. |
| `pick` | `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os`, `--gpu`로 모델 순위를 매깁니다. |
| `install` | `git clone` 계획을 보여 주고, `--yes`를 붙이면 실행합니다. |

터미널에서 실행:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## 모델

| 저장소 | 모델 | 언어 | 클론 | 디자인 | 상업적 이용 | macOS | 실측 글 |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | 조건부 | ✓ | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh(대만 표준중국어) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | 조건부 | ✓ | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | 불가 | ✓ | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

조건: Fish Audio Drama 3은 연 매출 50만 달러 미만이면 무료이며, TTS 호스팅 서비스에는 별도 계약이 필요합니다. IndexTTS-2.5는 월간 활성 사용자 1억 명 또는 연 매출 10억 위안을 넘으면 별도 라이선스가 필요합니다. OmniVoice 가중치는 CC-BY-NC로 비상업적 용도로만 쓸 수 있습니다.

## 비교 글

- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)

## 라이선스

- Skill: [MIT](../LICENSE).
- 모델마다 라이선스가 다릅니다. 위 표와 각 저장소의 라이선스 요약을 확인하세요.

## 작성자의 다른 글

[AI 도구와 게임 개발 글](https://terryl.in/ko/blog)을 15개 언어로 제공합니다.
