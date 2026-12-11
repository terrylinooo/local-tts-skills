# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex: подбирает и устанавливает локальный skill синтеза речи из 11 моделей с открытым кодом с учётом языка, клонирования или создания голоса, лицензии и оборудования.

## Возможности

- Сравнивает 11 локальных моделей TTS по языкам, встроенным голосам, клонированию, созданию голоса, лицензии и поддержке macOS.
- Рекомендует одну-две модели под ваш язык, оборудование и задачу.
- Устанавливает выбранный skill для Claude Code или Codex после того, как вы одобрите план.

## Установка

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Или попросите агента установить его.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Для одного проекта клонируйте в `.claude/skills/local-tts-skills` или `.agents/skills/local-tts-skills`. Если skill не виден, перезапустите агента.

Нужны Python 3.9+ и git. Каждый skill модели сам устанавливает среду и модель.

## Использование

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (или выберите skill через `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Или просто скажите

```text
Какая локальная модель TTS клонирует мой голос для игры на продажу?
Нужна офлайн-озвучка на вьетнамском на ноутбуке с Intel
Установи skill TTS, который создаёт голос по описанию
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Показывает ОС, GPU и установленные skills TTS. |
| `list` | Выводит сравнительную таблицу. |
| `pick` | Ранжирует модели по `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` и `--gpu`. |
| `install` | Показывает план `git clone`. `--yes` выполняет его. |

Из терминала:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Модели

| Репозиторий | Модель | Языки | Клонирование | Создание | Коммерческое использование | macOS | Статья с тестом |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | С условиями | ✓ | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (тайваньский мандаринский) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | С условиями | ✓ | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Нет | ✓ | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

Условия: Fish Audio Drama 3 бесплатна при годовой выручке до 500 000 долларов США, а для размещённого TTS-сервиса нужно отдельное соглашение. IndexTTS-2.5 требует отдельной лицензии свыше 100 миллионов активных пользователей в месяц или 1 миллиарда юаней годовой выручки. Веса OmniVoice распространяются по CC-BY-NC, только для некоммерческого использования.

## Сравнительные статьи

- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)

## Лицензия

- Skill: [MIT](../LICENSE).
- У каждой модели своя лицензия. См. таблицу выше и краткое описание лицензии в каждом репозитории.

## Ещё от автора

[Статьи об ИИ-инструментах и разработке игр](https://terryl.in/ru/blog) на 15 языках.
