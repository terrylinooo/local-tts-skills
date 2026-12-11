# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che sceglie e installa uno skill di sintesi vocale locale tra 11 modelli open source, in base alla lingua, alla necessità di clonare o creare voci, alla licenza e all'hardware.

## Cosa fa

- Confronta 11 modelli TTS locali per lingue, voci integrate, clonazione, creazione della voce, licenza e supporto macOS.
- Consiglia uno o due modelli per la tua lingua, il tuo hardware e il tuo uso.
- Installa lo skill scelto per Claude Code o Codex dopo che approvi il piano.

## Installazione

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Oppure chiedi al tuo agente di installarlo.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Per un solo progetto, clona in `.claude/skills/local-tts-skills` o `.agents/skills/local-tts-skills`. Se lo skill non compare, riavvia l'agente.

Servono Python 3.9+ e git. Ogni skill di modello installa da sé ambiente e modello.

## Utilizzo

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (oppure scegli lo skill con `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Oppure chiedilo a parole

```text
Quale modello TTS locale può clonare la mia voce per un gioco che vendo?
Mi serve una narrazione in vietnamita offline su un portatile Intel
Installa uno skill TTS che crea una voce da una descrizione
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Mostra sistema operativo, GPU e skill TTS installati. |
| `list` | Stampa la tabella di confronto. |
| `pick` | Ordina i modelli per `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` e `--gpu`. |
| `install` | Mostra il piano `git clone`. `--yes` lo esegue. |

Da terminale:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Modelli

| Repo | Modello | Lingue | Clonazione | Creazione | Uso commerciale | macOS | Articolo di prova |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Con condizioni | ✓ | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (mandarino di Taiwan) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Con condizioni | ✓ | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | No | ✓ | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

Condizioni: Fish Audio Drama 3 è gratuito sotto i 500.000 USD di fatturato annuo, e un servizio TTS in hosting richiede un accordo separato. IndexTTS-2.5 richiede una licenza separata oltre 100 milioni di utenti attivi mensili o 1 miliardo di RMB di fatturato annuo. I pesi di OmniVoice sono CC-BY-NC, solo per uso non commerciale.

## Articoli di confronto

- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)

## Licenza

- Skill: [MIT](../LICENSE).
- Ogni modello ha la sua licenza. Vedi la tabella sopra e il riepilogo della licenza in ogni repo.

## Altro dall'autore

[Articoli su strumenti di IA e sviluppo di videogiochi](https://terryl.in/it/blog) in 15 lingue.
