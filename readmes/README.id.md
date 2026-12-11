# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang memilih dan memasang skill text-to-speech lokal dari 11 model sumber terbuka, sesuai bahasa, kebutuhan kloning atau desain suara, lisensi, dan perangkat keras Anda.

## Fitur

- Membandingkan 11 model TTS lokal berdasarkan bahasa, suara bawaan, kloning, desain suara, lisensi, dan dukungan macOS.
- Merekomendasikan satu atau dua model untuk bahasa, perangkat keras, dan kebutuhan Anda.
- Memasang skill pilihan untuk Claude Code atau Codex setelah Anda menyetujui rencananya.

## Instalasi

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Atau minta agent Anda memasangnya.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Untuk satu proyek saja, clone ke `.claude/skills/local-tts-skills` atau `.agents/skills/local-tts-skills`. Jika skill tidak muncul, mulai ulang agent.

Butuh Python 3.9+ dan git. Setiap skill model menyiapkan lingkungan dan modelnya sendiri.

## Penggunaan

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (atau pilih skill lewat `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Atau cukup katakan

```text
Model TTS lokal mana yang bisa mengkloning suara saya untuk game yang saya jual?
Saya butuh narasi bahasa Vietnam offline di laptop Intel
Pasang skill TTS yang bisa mendesain suara dari deskripsi
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Menampilkan OS, GPU, dan skill TTS yang terpasang. |
| `list` | Mencetak tabel perbandingan. |
| `pick` | Mengurutkan model berdasarkan `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os`, dan `--gpu`. |
| `install` | Menampilkan rencana `git clone`. `--yes` menjalankannya. |

Dari terminal:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Model

| Repo | Model | Bahasa | Kloning | Desain | Komersial | macOS | Artikel uji |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Bersyarat | ✓ | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (Mandarin Taiwan) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Bersyarat | ✓ | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Tidak | ✓ | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

Syarat: Fish Audio Drama 3 gratis di bawah pendapatan tahunan USD 500.000, dan layanan TTS yang di-host memerlukan perjanjian terpisah. IndexTTS-2.5 memerlukan lisensi terpisah di atas 100 juta pengguna aktif bulanan atau pendapatan tahunan RMB 1 miliar. Bobot OmniVoice berlisensi CC-BY-NC, hanya untuk penggunaan nonkomersial.

## Artikel perbandingan

- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)

## Lisensi

- Skill: [MIT](../LICENSE).
- Setiap model punya lisensi sendiri. Lihat tabel di atas dan ringkasan lisensi di setiap repo.

## Lainnya dari penulis

[Artikel tentang alat AI dan pengembangan game](https://terryl.in/id/blog) dalam 15 bahasa.
