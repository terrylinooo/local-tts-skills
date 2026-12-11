# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der aus 11 Open-Source-Modellen einen lokalen Text-to-Speech-Skill auswählt und installiert, passend zu Sprache, Stimmklonen oder Stimmdesign, Lizenz und Hardware.

## Funktionen

- Vergleicht 11 lokale TTS-Modelle nach Sprachen, integrierten Stimmen, Stimmklonen, Stimmdesign, Lizenz und macOS-Unterstützung.
- Empfiehlt ein oder zwei Modelle für deine Sprache, Hardware und deinen Zweck.
- Installiert den gewählten Skill für Claude Code oder Codex, sobald du den Plan bestätigst.

## Installation

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Oder bitte deinen Agenten, ihn zu installieren.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Für ein einzelnes Projekt nach `.claude/skills/local-tts-skills` oder `.agents/skills/local-tts-skills` klonen. Fehlt der Skill, den Agenten neu starten.

Benötigt Python 3.9+ und git. Jeder Modell-Skill richtet seine Laufzeitumgebung und sein Modell selbst ein.

## Verwendung

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (oder den Skill mit `/skills` auswählen)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Oder einfach sagen

```text
Welches lokale TTS-Modell klont meine Stimme für ein Spiel, das ich verkaufe?
Ich brauche Offline-Sprecherstimme auf Vietnamesisch auf einem Intel-Laptop
Installiere einen TTS-Skill, der eine Stimme aus einer Beschreibung entwirft
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Zeigt Betriebssystem, GPU und installierte TTS-Skills. |
| `list` | Gibt die Vergleichstabelle aus. |
| `pick` | Sortiert Modelle nach `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` und `--gpu`. |
| `install` | Zeigt den `git clone`-Plan. `--yes` führt ihn aus. |

Im Terminal:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Modelle

| Repo | Modell | Sprachen | Klonen | Design | Kommerziell | macOS | Testartikel |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Mit Auflagen | ✓ | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (taiwanisches Mandarin) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Mit Auflagen | ✓ | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Nein | ✓ | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

Auflagen: Fish Audio Drama 3 ist unter 500.000 USD Jahresumsatz kostenlos, ein gehosteter TTS-Dienst braucht eine separate Vereinbarung. IndexTTS-2.5 braucht ab 100 Millionen monatlich aktiven Nutzern oder 1 Milliarde RMB Jahresumsatz eine separate Lizenz. Die OmniVoice-Gewichte stehen unter CC-BY-NC und sind nur für nichtkommerzielle Zwecke freigegeben.

## Vergleichsartikel

- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)

## Lizenz

- Skill: [MIT](../LICENSE).
- Jedes Modell hat eine eigene Lizenz. Siehe die Tabelle oben und die Lizenzübersicht im jeweiligen Repo.

## Mehr vom Autor

[Artikel über KI-Tools und Spieleentwicklung](https://terryl.in/de/blog) in 15 Sprachen.
