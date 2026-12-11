---
name: local-tts-skills
description: Pick and install a local text-to-speech skill for offline speech, voice cloning or voice design. Use for TTS model recommendations or when invoked as /local-tts-skills or $local-tts-skills.
argument-hint: "[list|pick|install|doctor] <needs>"
---

# Local TTS Skills

Run `python3 <skill-dir>/scripts/local_tts.py` from the user's project. Set `<skill-dir>` to this file's directory. For an empty request, show the [usage examples](README.md#use). Otherwise, run `doctor` first.

## Recommend a model

1. Map the request to `pick` flags. Use the `doctor` suggestions for `--os` and `--gpu` unless the user specifies other hardware.

   | Need | Flag |
   |---|---|
   | Japanese, Taiwanese Mandarin, Cantonese, Taiwanese Hokkien | `--lang ja`, `--lang zh-tw`, `--lang yue`, `--lang Taiwanese`, respectively |
   | Clone a recording | `--clone` |
   | Voice from a description | `--design` |
   | Ready-made voice | `--builtin` |
   | Sell, monetize or ship in a product | `--commercial` |
   | Apple Silicon or Intel Mac | `--os macos --gpu apple` or `--os macos --gpu intel` |
   | CPU only | `--gpu none` |

2. Give the top one or two matches with a reason, a limit and the license terms from [models.json](references/models.json). Treat OmniVoice as non-commercial and state the conditions for Fish Audio Drama 3 and IndexTTS-2.5.
3. Use `list` for a full comparison. If nothing matches, name a filter to relax and rerun `pick`.

## Install

1. Run `install <repo>` and show the plan. Add `--codex` for Codex and `--project` for the current project.
2. Get approval before rerunning with `--yes`. If the skill is missing, tell the user to restart the agent.
3. Run the installed skill's `doctor` and show its `setup` plan. Get separate approval before downloading the model.
4. Before cloning a voice, ask for a reference recording the user has the right to use.

## Hands-on tests

- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
