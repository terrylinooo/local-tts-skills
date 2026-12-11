# local-tts-skills

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, chọn và cài một skill chuyển văn bản thành giọng nói chạy cục bộ trong 11 mô hình mã nguồn mở, theo ngôn ngữ, nhu cầu nhân bản hay thiết kế giọng, giấy phép và phần cứng của bạn.

## Tính năng

- So sánh 11 mô hình TTS cục bộ theo ngôn ngữ, giọng có sẵn, nhân bản giọng, thiết kế giọng, giấy phép và hỗ trợ macOS.
- Đề xuất một hoặc hai mô hình hợp với ngôn ngữ, phần cứng và mục đích của bạn.
- Cài skill đã chọn cho Claude Code hoặc Codex sau khi bạn duyệt kế hoạch.

## Cài đặt

**Claude Code**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.claude/skills/local-tts-skills
```

**Codex**

```bash
git clone https://github.com/terrylinooo/local-tts-skills ~/.agents/skills/local-tts-skills
```

Hoặc nhờ agent cài giúp.

```text
Install this skill: https://github.com/terrylinooo/local-tts-skills
```

Chỉ dùng cho một dự án thì clone vào `.claude/skills/local-tts-skills` hoặc `.agents/skills/local-tts-skills`. Nếu không thấy skill, hãy khởi động lại agent.

Cần Python 3.9+ và git. Skill của từng mô hình tự cài môi trường và mô hình.

## Cách dùng

**Claude Code**

```text
/local-tts-skills doctor
/local-tts-skills list
/local-tts-skills pick clone my voice in Japanese for a commercial game
/local-tts-skills pick a built-in voice that runs on my laptop CPU
/local-tts-skills install voxcpm2-tts
```

**Codex** (hoặc chọn skill bằng `/skills`)

```text
$local-tts-skills doctor
$local-tts-skills pick design a voice on my Mac
$local-tts-skills install ming-tts
```

### Hoặc cứ nói thẳng

```text
Mô hình TTS cục bộ nào nhân bản được giọng tôi cho game tôi bán?
Tôi cần lời dẫn tiếng Việt chạy offline trên laptop Intel
Cài một skill TTS thiết kế giọng từ mô tả
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Hiện hệ điều hành, GPU và các skill TTS đã cài. |
| `list` | In bảng so sánh. |
| `pick` | Xếp hạng mô hình theo `--lang`, `--clone`, `--design`, `--builtin`, `--commercial`, `--os` và `--gpu`. |
| `install` | Hiện kế hoạch `git clone`. `--yes` sẽ chạy kế hoạch. |

Từ terminal:

```bash
python3 scripts/local_tts.py pick --lang ja --clone --commercial --os linux --gpu intel
python3 scripts/local_tts.py install voxcpm2-tts
```

## Mô hình

| Repo | Mô hình | Ngôn ngữ | Nhân bản | Thiết kế | Thương mại | macOS | Bài thử nghiệm |
|---|---|---|---|---|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | 30 | ✓ | ✓ | ✓ | ✓ | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | 8 | — | — | ✓ | ✓ | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | 7 | ✓ | ✓ | ✓ | ✓ | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | 14 | ✓ | — | Có điều kiện | ✓ | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | 8 | ✓ | — | ✓ | ✓ | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | zh (tiếng Hoa Đài Loan) | ✓ | — | ✓ | Apple Silicon | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | 10 | ✓ | — | ✓ | ✓ | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | 23 | ✓ | — | ✓ | Apple Silicon | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | zh, en | ✓ | — | ✓ | ✓ | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | zh, en, ja, es, ar | ✓ | — | Có điều kiện | ✓ | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | 646 | ✓ | ✓ | Không | ✓ | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

Điều kiện: Fish Audio Drama 3 miễn phí khi doanh thu năm dưới 500.000 USD, còn dịch vụ TTS lưu trữ cần thỏa thuận riêng. IndexTTS-2.5 cần giấy phép riêng khi vượt 100 triệu người dùng hoạt động hằng tháng hoặc 1 tỷ NDT doanh thu năm. Trọng số OmniVoice theo CC-BY-NC, chỉ dùng phi thương mại.

## Bài so sánh

- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)

## Giấy phép

- Skill: [MIT](../LICENSE).
- Mỗi mô hình có giấy phép riêng. Xem bảng phía trên và phần tóm tắt giấy phép trong từng repo.

## Thêm từ tác giả

[Bài viết về công cụ AI và phát triển game](https://terryl.in/vi/blog) bằng 15 ngôn ngữ.
