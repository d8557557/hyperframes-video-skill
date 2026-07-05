# 🎬 hyperframes-video — HyperFrames 影片製作技能

> 使用 HyperFrames + GSAP 在 HTML 中建立動畫 Composition，算繪為 MP4 影片，並可加入 AI 背景圖、TTS 口白與背景音樂。

---

## 📌 簡介

**hyperframes-video** 是 [OpenCode](https://github.com/d8557557/opencode) / Claude Code 專用的**短影片自動化製作技能**。從腳本規劃、AI 生圖、GSAP 動畫編排、HyperFrames 算繪，到 edge-tts 配音與 BGM 混音，一條龍完成。

非常適合製作：
- 🛍️ **電商行銷短影片**
- 📚 **書籍/商品推廣影片**
- 🎯 **社群廣告 Reels / Shorts**
- 📖 **說書/知識型短影音**

---

## ✨ 特色

| 特色 | 說明 |
|------|------|
| 🎨 **AI 生圖整合** | 串接 draw 技能自動為每個場景生成背景圖 |
| ✍️ **GSAP 動畫** | 專業級的入場、轉場、文字動畫效果 |
| 🎬 **HyperFrames 算繪** | Chrome headless 逐幀算繪，1080×1920 高畫質 |
| 🗣️ **edge-tts 口白** | 支援多種語音（推薦台灣女聲 HsiaoChen） |
| 🎵 **BGM 混音** | 自動下載背景音樂、延遲對位、音量調整 |
| 🔄 **CI 支援** | 內建 GitHub Actions 工作流程 |

---

## 🚀 工作流程

```
① 規劃腳本（場景數、文案、時間）→ 使用者確認
    ↓
② 生成背景圖片（draw 技能，每場景 1024×1536）
    ↓
③ 撰寫 index.html（GSAP 主時間軸 + bottom-board 大字）
    ↓
④ 安裝相依套件（npm install hyperframes）
    ↓
⑤ hyperframes 算繪無聲影片
    ↓
⑥ build_audio.py 後製（TTS 口白 + BGM + 混音）
    ↓
⑦ 產出最終影片 🎬
```

---

## 📂 專案結構

```
hyperframes-video-skill/
├── SKILL.md                          # 🧠 核心技能定義（完整影片製作流程）
├── README.md                         # 📖 本文件
├── LICENSE                           # ⚖️ MIT 授權
├── .gitignore                        # 🙈 Git 忽略規則
├── .github/workflows/
│   └── ci.yml                        # 🔄 GitHub Actions CI
├── templates/
│   ├── index.html                    # 📄 GSAP Composition 模板
│   └── build_audio.py                # 🎵 音訊後製腳本模板
└── examples/
    ├── script-example.md             # 📝 範例影片腳本
    ├── index.html                    # 🌐 完整 Composition 範例
    └── build_audio.py                # 🐍 完整後製管線範例
```

---

## 📦 templates / 模板說明

### `templates/index.html` — GSAP Composition 模板

1080×1920 直式影片模板，包含：
- 單一 `<section>` composition（`data-duration` 可自訂）
- 場景分層（`div.scene`），GSAP 控制 `autoAlpha` 切換
- `.bottom-board` 底部半透明文字區塊（`backdrop-filter: blur`）
- 大字標題（80~100px）+ 內文（50~60px）
- 完整的 GSAP timeline 結構

### `templates/build_audio.py` — 音訊後製腳本模板

Python 腳本模板，包含：
- edge-tts 多語音生成（支援不同語音 + 加速）
- SoundHelix BGM 自動下載
- ffmpeg `adelay` + `amix` 混音
- 最終影片合併

---

## 📝 使用方式

### 在 OpenCode / Claude Code 中使用

說關鍵詞載入技能：

> 「**用 hyperframes 做影片**」「**hyperframes 算繪**」
> 「**做影片**」「**產出影片**」「**影片製作**」

### 快速開始

```bash
# 1. 建立專案
New-Item -ItemType Directory -Path "generated/my-video" -Force
cd generated/my-video

# 2. 安裝 hyperframes
npm.cmd init -y
npm.cmd install hyperframes

# 3. 撰寫 index.html（GSAP 動畫）

# 4. 算繪
npx.cmd hyperframes render . -c index.html -o my-video.mp4 --quiet

# 5. 後製音訊
pip install edge-tts
$env:PYTHONIOENCODING='utf-8'; python build_audio.py
```

---

## ⚙️ 技術棧

| 工具 | 版本要求 | 用途 |
|------|---------|------|
| **HyperFrames** | ^0.6.93 | Chrome headless 逐幀算繪引擎 |
| **GSAP** | 3.14+ | JavaScript 動畫時間軸 |
| **FFmpeg** | 系統安裝 | 影片編碼、音訊混合 |
| **edge-tts** | 最新 | 微軟 AI 語音合成 |
| **Python** | 3.10+ | 音訊後製腳本 |

---

## 🔄 GitHub Actions CI

每次 Push 會自動：
1. ✅ 檢查 SKILL.md 格式
2. ✅ 驗證 Python 腳本語法
3. ✅ 確認模板檔案完整性

---

## 🗣️ 支援的 TTS 語音

| 語音 | 性別 | 說明 |
|:----|:----:|:------|
| `zh-TW-HsiaoChenNeural` | 女 | 自然親切，**推薦使用** |
| `zh-TW-HsiaoYuNeural` | 女 | 活潑年輕 |
| `zh-TW-YunJheNeural` | 男 | ⚠️ edge-tts 服務端已損壞 |
| `zh-CN-YunxiNeural` | 男 | 中國口音，唯一可用男聲替代 |

---

## ⚖️ 授權

[MIT License](./LICENSE) — 歡迎自由使用、改寫、分享！

---

## 🤝 貢獻

歡迎提交 Issue 或 PR！如果有更好的動畫效果、轉場設計或 TTS 整合改進，歡迎一起讓這個技能更強大 💪
