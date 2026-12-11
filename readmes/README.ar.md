# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يختار ويثبّت skill لتحويل النص إلى كلام محليًا من بين 11 نموذجًا مفتوح المصدر، بحسب لغتك وحاجتك إلى استنساخ الصوت أو تصميمه والترخيص والعتاد.

## ماذا يفعل

- يقارن 11 نموذج TTS محليًا من حيث اللغات والأصوات المدمجة والاستنساخ وتصميم الصوت والترخيص ودعم macOS.
- يوصي بنموذج أو نموذجين بحسب لغتك وعتادك واستخدامك.
- يثبّت الـ skill المختار لـ Claude Code أو Codex بعد موافقتك على الخطة.

## التثبيت

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

أو اطلب من وكيلك تثبيته.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

لمشروع واحد فقط، انسخه إلى `.claude/skills/local-tts-skills` أو `.agents/skills/local-tts-skills`. إذا لم يظهر الـ skill، أعد تشغيل الوكيل.

يتطلب Python 3.9+ وgit. كل skill نموذج يُعدّ بيئته ونموذجه بنفسه.

## الاستخدام

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (أو اختر الـ skill عبر `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### أو قلها ببساطة

```text
أي نموذج TTS محلي يستنسخ صوتي للعبة سأبيعها؟
أحتاج تعليقًا صوتيًا بالفيتنامية دون اتصال على حاسوب محمول بمعالج Intel
ثبّت skill لتحويل النص إلى كلام يصمم صوتًا من وصف
```

| الأمر الفرعي | ماذا يفعل |
|---|---|
| `doctor` | يعرض نظام التشغيل ووحدة GPU وskills تحويل النص إلى كلام المثبّتة. |
| `list` | يطبع جدول المقارنة. |
| `pick` | يرتّب النماذج بحسب `--lang` و`--clone` و`--design` و`--builtin` و`--commercial` و`--os` و`--gpu`. |
| `install` | يعرض خطة `git clone`، و`--yes` ينفّذها. |

من الطرفية:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## النماذج

| المستودع | النموذج | اللغات | الاستنساخ | التصميم | الاستخدام التجاري | macOS | مقال الاختبار |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | بشروط | ✓ | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (ماندرين تايوان) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | بشروط | ✓ | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | لا | ✓ | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

الشروط: Fish Audio Drama 3 مجاني ما دامت الإيرادات السنوية أقل من 500 ألف دولار أمريكي، وتحتاج خدمة TTS مستضافة إلى اتفاقية منفصلة. يحتاج IndexTTS-2.5 إلى ترخيص منفصل عند تجاوز 100 مليون مستخدم نشط شهريًا أو مليار يوان صيني من الإيرادات السنوية. أوزان OmniVoice مرخّصة بـ CC-BY-NC للاستخدام غير التجاري فقط.

## مقالات المقارنة

- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)

## الترخيص

- الـ skill: [MIT](../LICENSE).
- لكل نموذج ترخيصه الخاص. راجع الجدول أعلاه وملخص الترخيص في كل مستودع.

## المزيد من الكاتب

[مقالات عن أدوات الذكاء الاصطناعي وتطوير الألعاب](https://terryl.in/ar/blog) بـ 15 لغة.
