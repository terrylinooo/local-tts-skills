# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui choisit et installe un skill de synthèse vocale locale parmi 11 modèles open source, selon votre langue, vos besoins de clonage ou de création de voix, la licence et votre matériel.

## Fonctionnalités

- Compare 11 modèles TTS locaux : langues, voix intégrées, clonage, création de voix, licence et prise en charge de macOS.
- Recommande un ou deux modèles selon votre langue, votre matériel et votre usage.
- Installe le skill choisi pour Claude Code ou Codex une fois le plan approuvé.

## Installation

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Vous pouvez aussi demander à votre agent de l'installer.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Pour un seul projet, clonez dans `.claude/skills/local-tts-skills` ou `.agents/skills/local-tts-skills`. Si le skill n'apparaît pas, redémarrez l'agent.

Il faut Python 3.9+ et git. Chaque skill de modèle installe lui-même son environnement et son modèle.

## Utilisation

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (ou choisissez le skill avec `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Ou demandez-le simplement

```text
Quel modèle TTS local peut cloner ma voix pour un jeu que je vends ?
Je veux une narration en vietnamien hors ligne sur un portable Intel
Installe un skill TTS qui crée une voix à partir d'une description
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Affiche l'OS, le GPU et les skills TTS installés. |
| `list` | Affiche le tableau comparatif. |
| `pick` | Classe les modèles selon `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` et `--gpu`. |
| `install` | Affiche le plan `git clone`. `--yes` l'exécute. |

Depuis un terminal :

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Modèles

| Dépôt | Modèle | Langues | Clonage | Création | Commercial | macOS | Article de test |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Sous conditions | ✓ | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (mandarin de Taïwan) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Sous conditions | ✓ | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Non | ✓ | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

Conditions : Fish Audio Drama 3 est gratuit sous 500 000 USD de chiffre d'affaires annuel, et un service TTS hébergé exige un accord séparé. IndexTTS-2.5 exige une licence séparée au-delà de 100 millions d'utilisateurs actifs mensuels ou d'un milliard de RMB de chiffre d'affaires annuel. Les poids d'OmniVoice sont sous CC-BY-NC, pour un usage non commercial uniquement.

## Articles comparatifs

- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)

## Licence

- Skill : [MIT](../LICENSE).
- Chaque modèle a sa propre licence. Voir le tableau ci-dessus et le résumé de licence de chaque dépôt.

## Du même auteur

[Articles sur les outils d'IA et le développement de jeux](https://terryl.in/fr/blog) en 15 langues.
