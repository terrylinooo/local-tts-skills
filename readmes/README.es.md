# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que elige e instala un skill de texto a voz local entre 11 modelos de código abierto, según tu idioma, si necesitas clonar o diseñar voces, la licencia y tu hardware.

## Qué hace

- Compara 11 modelos TTS locales por idiomas, voces integradas, clonación, diseño de voz, licencia y compatibilidad con macOS.
- Recomienda uno o dos modelos para tu idioma, hardware y uso.
- Instala el skill elegido para Claude Code o Codex cuando apruebas el plan.

## Instalación

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

También puedes pedirle a tu agente que lo instale.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Para un solo proyecto, clónalo en `.claude/skills/local-tts-skills` o `.agents/skills/local-tts-skills`. Si el skill no aparece, reinicia el agente.

Necesitas Python 3.9+ y git. Cada skill de modelo instala su propio entorno y su modelo.

## Uso

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (o elige el skill con `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### O simplemente pídelo

```text
¿Qué modelo TTS local puede clonar mi voz para un juego que voy a vender?
Necesito narración en vietnamita sin conexión en un portátil Intel
Instala un skill TTS que diseñe una voz a partir de una descripción
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Muestra el sistema operativo, la GPU y los skills TTS instalados. |
| `list` | Imprime la tabla comparativa. |
| `pick` | Ordena los modelos según `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` y `--gpu`. |
| `install` | Muestra el plan de `git clone`. `--yes` lo ejecuta. |

Desde una terminal:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Modelos

| Repo | Modelo | Idiomas | Clonación | Diseño | Uso comercial | macOS | Artículo de prueba |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Con condiciones | ✓ | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (mandarín de Taiwán) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Con condiciones | ✓ | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | No | ✓ | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

Condiciones: Fish Audio Drama 3 es gratis por debajo de 500 000 USD de ingresos anuales, y un servicio TTS alojado requiere un acuerdo aparte. IndexTTS-2.5 requiere una licencia aparte por encima de 100 millones de usuarios activos mensuales o 1000 millones de RMB de ingresos anuales. Los pesos de OmniVoice son CC-BY-NC, solo para uso no comercial.

## Artículos comparativos

- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)

## Licencia

- Skill: [MIT](../LICENSE).
- Cada modelo tiene su propia licencia. Consulta la tabla anterior y el resumen de licencia de cada repo.

## Más del autor

[Artículos sobre herramientas de IA y desarrollo de juegos](https://terryl.in/es/blog) en 15 idiomas.
