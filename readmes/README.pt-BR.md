# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que escolhe e instala um skill de texto para fala local entre 11 modelos open source, de acordo com seu idioma, a necessidade de clonar ou criar vozes, a licença e o seu hardware.

## O que faz

- Compara 11 modelos TTS locais por idiomas, vozes integradas, clonagem, criação de voz, licença e suporte a macOS.
- Recomenda um ou dois modelos para seu idioma, hardware e uso.
- Instala o skill escolhido no Claude Code ou no Codex depois que você aprova o plano.

## Instalação

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Ou peça ao seu agente para instalar.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Para um único projeto, clone em `.claude/skills/local-tts-skills` ou `.agents/skills/local-tts-skills`. Se o skill não aparecer, reinicie o agente.

Requer Python 3.9+ e git. Cada skill de modelo instala o próprio ambiente e o modelo.

## Uso

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (ou escolha o skill com `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Ou é só pedir

```text
Qual modelo TTS local consegue clonar minha voz para um jogo que vou vender?
Preciso de narração em vietnamita offline em um notebook Intel
Instale um skill TTS que cria uma voz a partir de uma descrição
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Mostra o sistema operacional, a GPU e os skills TTS instalados. |
| `list` | Mostra a tabela comparativa. |
| `pick` | Ordena os modelos por `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` e `--gpu`. |
| `install` | Mostra o plano de `git clone`. `--yes` executa. |

No terminal:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Modelos

| Repo | Modelo | Idiomas | Clonagem | Criação | Uso comercial | macOS | Artigo de teste |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Com condições | ✓ | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (mandarim de Taiwan) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Com condições | ✓ | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Não | ✓ | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

Condições: o Fish Audio Drama 3 é gratuito abaixo de US$ 500 mil de receita anual, e um serviço de TTS hospedado exige um acordo à parte. O IndexTTS-2.5 exige uma licença à parte acima de 100 milhões de usuários ativos mensais ou RMB 1 bilhão de receita anual. Os pesos do OmniVoice são CC-BY-NC, só para uso não comercial.

## Artigos comparativos

- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)

## Licença

- Skill: [MIT](../LICENSE).
- Cada modelo tem a própria licença. Veja a tabela acima e o resumo de licença de cada repo.

## Mais do autor

[Artigos sobre ferramentas de IA e desenvolvimento de jogos](https://terryl.in/pt/blog) em 15 idiomas.
