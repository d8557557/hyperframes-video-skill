---
name: hyperframes-video
description: HyperFrames 影片製作技能。使用 hyperframes + GSAP 在 HTML 中建立動畫 composition，算繪為 MP4 影片，並可加入 AI 背景圖、TTS 口白與背景音樂。說「用 hyperframes 做影片」「hyperframes 算繪」「做影片」「產出影片」「影片製作」時載入。
---

# HyperFrames 影片製作技能

## 觸發情境
使用者說出：
- 「用 hyperframes 做影片」「hyperframes 算繪」
- 「做一個影片」「產出影片」「製作動畫影片」「算繪輸出」
- 「做一段短影片」「做行銷影片」

## 核心工作流程（完整整合版）

本流程適用於「短影片行銷廣告」類型：AI 生成背景圖 → HTML 編排場景 → HyperFrames 算繪 → edge-tts 口白 + BGM 後製混音。

### 整體流程速覽

```
① 規劃腳本（場景數、文案、時間）→ ② 使用者確認 → ③ 生圖（draw 技能）
→ ④ 撰寫 index.html（GSAP 主時間軸 + bottom-board 大字排版）
→ ⑤ 安裝依賴 → ⑥ hyperframes 算繪無聲影片 → ⑦ build_audio.py 產出最終影片
```

---

### Step 1 — 建立專案目錄

```bash
New-Item -ItemType Directory -Path "generated/<專案名稱>" -Force
```

內含：
- `index.html` — composition 主檔
- `images/` — 背景圖目錄
- `build_audio.py` — 音訊後製腳本

---

### Step 2 — 規劃腳本並請使用者確認

輸出完整腳本總覽，包含：

- **場景數量與順序**
- **每場景背景圖描述**（供後續 draw 技能生圖）
- **每場景秒數 + 場景間停頓**（建議 pause 約 1.5s）
- **每場景口白文字**（用於 edge-tts 生成）
- **總影片長度**（各場景 dur + 各 pause 總和）
- **BGM 曲風建議**（輕快 / 溫暖 / 懸疑等）

範例輸出：

```
===== 影片腳本總覽（共 6 場景，總長 35s，30fps，1080×1920）=====

場景 1（0.0〜6.3s，pause 1.5s）
  背景：書店貨架一角，漫畫區缺貨空架
  口白（女聲 zh-TW-HsiaoChenNeural）：
    「親愛的～你訂的那本《進擊的薯片》目前缺貨中⋯⋯」
  字數：20 字

場景 2（7.8〜12.3s，pause 1.5s）
  背景：可愛店員抱著一疊書道歉
  口白：真的很不好意思！
  字數：8 字

⋯（類推）
====================================

以上腳本是否 OK？請確認後開始執行。
```

**務必等待使用者明確回覆「OK」後，才進入下一步。**

---

### Step 3 — 生成背景圖片（draw 技能）

載入 **draw 技能**，為每個場景生成 1024×1536（直式）背景圖。

- 圖片描述需具體（場景氛圍、色調、構圖）
- 存檔命名：`images/bg1.png`、`images/bg2.png`...
- 若使用者已提供圖片則跳過此步驟

---

### Step 4 — 撰寫 index.html

#### ⚠️ 重要：單一 composition 模式（已验证可行）

HyperFrames **不支援多個 `<section data-composition-id>` 自動加總總時長**。請使用 **單一 section** 搭配 GSAP 控制多場景切換：

- 只有一個 `<section data-composition-id="root" data-duration="總秒數">`
- 各場景用 `<div class="scene">` 分層，GSAP 控制 `autoAlpha` 切換
- `data-duration` 設為影片總長（全部場景加 pause 的總和）

#### 基本結構（直式 1080×1920）

```html
<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>專案名稱</title>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@500;700;900&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body { width: 1080px; height: 1920px; overflow: hidden; font-family: 'Noto Sans TC', sans-serif; background: #000; }

    /* ── 單一 composition ── */
    section[data-composition-id] {
      position: absolute; top: 0; left: 0;
      width: 1080px; height: 1920px;
      overflow: hidden;
    }

    /* ── 場景分層（不用 section，用 div.scene） ── */
    .scene {
      position: absolute; top: 0; left: 0;
      width: 100%; height: 100%;
    }
    .scene .bg {
      position: absolute; top: 0; left: 0;
      width: 100%; height: 100%;
      object-fit: cover;
    }
    .scene .overlay {
      position: absolute; top: 0; left: 0;
      width: 100%; height: 100%;
      background: linear-gradient(to bottom, rgba(0,0,0,0.05) 0%, rgba(0,0,0,0.20) 100%);
    }

    /* ── 底部半透明文字區塊 ── */
    .bottom-board {
      position: absolute; bottom: 0; left: 0;
      width: 100%;
      padding: 60px 70px 120px;
      background: rgba(0,0,0,0.30);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      display: flex; flex-direction: column; align-items: center; justify-content: flex-end;
      pointer-events: none;
    }
    .bottom-board .title {
      font-size: 95px; font-weight: 900; color: #fff;
      line-height: 1.35; text-align: center; margin-bottom: 20px;
      text-shadow: 0 2px 12px rgba(0,0,0,0.5);
    }
    .bottom-board .body {
      font-size: 52px; font-weight: 500; color: #f5f5f5;
      line-height: 1.55; text-align: center; margin-bottom: 14px;
    }
    .bottom-board .body-sm {
      font-size: 50px; font-weight: 500; color: #f0f0f0;
      line-height: 1.55; text-align: center; margin-bottom: 12px;
    }
    .bottom-board .tags {
      font-size: 50px; font-weight: 700; color: #ffd700;
      text-align: center;
    }
    .bottom-board .cta {
      font-size: 55px; font-weight: 700; color: #ffbb00;
      text-align: center; margin-top: 10px;
    }
  </style>
</head>
<body>

  <!-- 單一 composition，data-duration 設為影片總長 -->
  <section data-composition-id="root" data-start="0" data-duration="25" data-width="1080" data-height="1920">

    <!-- 場景 1 -->
    <div class="scene" id="scene1">
      <img class="bg" src="images/bg1.png" alt="">
      <div class="overlay"></div>
      <div class="bottom-board">
        <div class="title">親愛的～</div>
        <div class="body">你訂的那本《進擊的薯片》<br>目前缺貨中⋯⋯</div>
      </div>
    </div>

    <!-- 場景 2（初始隱藏，GSAP 控制切換） -->
    <div class="scene" id="scene2">
      <img class="bg" src="images/bg2.png" alt="">
      <div class="overlay"></div>
      <div class="bottom-board">
        <div class="title">不好意思！</div>
        <div class="body">讓你等了那麼久⋯⋯</div>
      </div>
    </div>

    <!-- 場景 3 ...（類推）-->

  </section>

  <script>
  (function() {
    "use strict";
    const s1 = document.getElementById('scene1');
    const s2 = document.getElementById('scene2');

    // 各場景文字
    const s1Title = s1.querySelector('.title');
    const s1Body  = s1.querySelector('.body');
    const s2Title = s2.querySelector('.title');
    const s2Body  = s2.querySelector('.body');

    // === 初始狀態 ===
    gsap.set(s2, { autoAlpha: 0 });            // 場景 2 隱藏
    gsap.set([s1Title, s1Body],  { y: 120, autoAlpha: 0 });
    gsap.set([s2Title, s2Body],  { y: 120, autoAlpha: 0 });

    // === 主時間軸 ===
    var tl = gsap.timeline({ paused: true });

    // 場景 1：文字滑入（0.3s ~ 1.4s）
    tl.to(s1Title, { y: 0, autoAlpha: 1, duration: 0.7, ease: 'power3.out' }, 0.3);
    tl.to(s1Body,  { y: 0, autoAlpha: 1, duration: 0.7, ease: 'power3.out' }, 0.7);

    // 轉場：淡出場景 1 → 顯示場景 2
    tl.to(s1, { autoAlpha: 0, duration: 0.5, ease: 'power2.out' }, 6.0);
    tl.set(s2, { autoAlpha: 1 }, 6.5);

    // 場景 2 文字滑入
    tl.to(s2Title, { y: 0, autoAlpha: 1, duration: 0.7, ease: 'power3.out' }, 6.8);
    tl.to(s2Body,  { y: 0, autoAlpha: 1, duration: 0.7, ease: 'power3.out' }, 7.2);

    // === 註冊 timeline（key 必須是 "root"，與 data-composition-id 對應） ===
    window.__timelines = {};
    window.__timelines["root"] = tl;

  })();
  </script>
</body>
</html>
```

#### ⚠️ 關鍵規則（血淚教訓！）

| 規則 | 說明 |
|------|------|
| **只用一個 `<section>`** | HyperFrames 不支援多個 section 自動加總時長。**請用單一 section**，data-composition-id="root"，data-duration=總秒數。 |
| **`window.__timelines` key 必須是 "root"** | `window.__timelines["root"] = tl`，與 `data-composition-id="root"` 對應。不要用 `{ main: masterTL }`，否則 `staticDuration` 會錯誤。 |
| **所有 timeline 需 `{ paused: true }`** | HyperFrames 以程式方式推進時間軸，不允許自動播放。 |
| **GSAP 不可用 `repeat: -1`** | 無限循環會破壞 HyperFrames 的 deterministic capture。用有限次數：`repeat: Math.floor(剩餘時間 / 單次週期) - 1` |
| **場景切換用 GSAP 控制** | 所有場景放在同一 section 內用 `<div class="scene">` 分層，初始 `gsap.set(s2, { autoAlpha: 0 })`，透過 GSAP 控制淡入淡出。 |
| **文字放在 `.bottom-board`** | 位於畫面底部，使用 `backdrop-filter: blur(20px)` + 半透明背景確保可讀性。`rgba(0,0,0,0.30)` 讓背景圖更清楚。 |
| **字體大小範圍** | 標題 **80~100px**、內文 **50~60px**，配合每行字數調整。字數少用上限，字數多用下限。 |

---

### Step 5 — 安裝依賴

```json
{
  "dependencies": {
    "hyperframes": "^0.6.93"
  }
}
```

> **注意**：不需安裝 `ffmpeg-static`。使用系統全域 ffmpeg（`C:\tools\ffmpeg\bin\ffmpeg.exe`）或 PATH 中的 ffmpeg 即可。

執行安裝（PowerShell execution policy 問題需用 `npm.cmd`）：

```bash
cd "generated/<專案名稱>"
npm.cmd install --ignore-scripts --loglevel=warn
```

---

### Step 6 — 算繪無聲影片

```bash
npx.cmd hyperframes render . -c index.html -o <專案名>.mp4 --quiet
```

- **DIR 參數是專案目錄（`.`）**，不是 HTML 檔案路徑
- `-c index.html` 指定 composition 檔案
- `-o` 指定輸出檔名
- 產出為無聲 MP4（音訊後製）

#### 驗證成功

檢查 HyperFrames compile log 需包含：

```
[INFO] Compiled composition metadata {"entryFile":"index.html","staticDuration":25,...}
```

- **`staticDuration` 必須等於你設定的總秒數**（如 25）。如果只有 7.5 或更小，表示總時長沒被正確辨識。
- 檢查 `duration resolved` → `durationSeconds` 是否正確。
- 若有 `FrameCapture] Sub-composition timelines not registered`，表示 `window.__timelines` key 與 `data-composition-id` 不匹配。

---

### Step 7 — 撰寫 build_audio.py（後製音訊管線）

這支 Python 腳本負責：
1. 用 **edge-tts** 生成每場景口白（台灣女聲 `zh-TW-HsiaoChenNeural`，加速 25%）
2. 下載免費 BGM（SoundHelix）
3. 用 ffmpeg **adelay** 將各音軌延遲至對應時間點，**amix** 混合
4. 與無聲影片合併為最終 MP4

#### 完整 build_audio.py 範本（支援多語音）

```python
import asyncio, subprocess, os, shutil, tempfile

PROJ = os.path.dirname(os.path.abspath(__file__))
FFMPEG = shutil.which("ffmpeg") or r"C:\tools\ffmpeg\bin\ffmpeg.exe"
TOTAL_DURATION = 25      # 總秒數（與 data-duration 一致）
OUTPUT_VIDEO = os.path.join(PROJ, "專案名.mp4")
FINAL_OUTPUT = os.path.join(PROJ, "專案名_final.mp4")

# ─── 場景設定 ───
# (start_sec, text, voice, rate)
# rate = "" 表示不加速（某些語音不支援 --rate）
scenes = [
    (0.3,
     "第一句口白文字",
     "zh-TW-HsiaoChenNeural",   # 語音
     "+25%"),                    # 加速 25%

    (7.3,
     "第二句口白文字",
     "zh-TW-HsiaoChenNeural",
     "+25%"),

    (17.3,
     "第三句口白文字",
     "zh-TW-HsiaoChenNeural",
     "+25%"),
]

TMP = tempfile.gettempdir()
BGM_URL = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"
BGM_PATH = os.path.join(TMP, "bgm.mp3")

# ─── 1. 生成 TTS ───
async def gen_tts():
    for i, (start, text, voice, rate) in enumerate(scenes):
        out = os.path.join(TMP, f"voice{i}.mp3")
        cmd = ["edge-tts", "--voice", voice]
        if rate:
            cmd.extend(["--rate", rate])
        cmd.extend(["--text", text, "--write-media", out])
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"  voice{i}.mp3 done ({voice}, {len(text)} chars)")

asyncio.run(gen_tts())

# ─── 2. 下載 BGM ───
if not os.path.exists(BGM_PATH):
    subprocess.run(["curl.exe", "-Lo", BGM_PATH, BGM_URL], check=True, capture_output=True)
    print("  BGM downloaded")

# ─── 3. 混合音軌 ───
adelay_filters = []
for i, item in enumerate(scenes):
    start = item[0]
    delay_ms = int(start * 1000)
    adelay_filters.append(f"[{i+1}:a]adelay={delay_ms}:all=1[v{i}]")

adelay_filter_str = "; ".join(adelay_filters)

voice_inputs = []
for i, item in enumerate(scenes):
    voice_path = os.path.join(TMP, f"voice{i}.mp3")
    voice_inputs.extend(["-i", voice_path])

fade_start = TOTAL_DURATION - 1.5
bgm_filter = f"[0:a]atrim=0:{TOTAL_DURATION},afade=t=in:st=0:d=1.5,afade=t=out:st={fade_start}:d=1.5,volume=0.08[bgm]"

amix_inputs = "[bgm]"
for i in range(len(scenes)):
    amix_inputs += f"[v{i}]"

amix_filter = f"{amix_inputs}amix=inputs={len(scenes)+1}:duration=first:dropout_transition={TOTAL_DURATION}"
filter_complex = f"{bgm_filter}; {adelay_filter_str}; {amix_filter}"

cmd_mix = [
    FFMPEG, "-y", "-i", BGM_PATH,
] + voice_inputs + [
    "-filter_complex", filter_complex,
    "-ac", "2", os.path.join(TMP, "audio_mixed.wav")
]
subprocess.run(cmd_mix, check=True, capture_output=True)
print("  Audio mixed")

# ─── 4. 合併影片 ───
cmd_merge = [
    FFMPEG, "-y",
    "-i", OUTPUT_VIDEO,
    "-i", os.path.join(TMP, "audio_mixed.wav"),
    "-map", "0:v", "-map", "1:a",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
    "-shortest", FINAL_OUTPUT
]
subprocess.run(cmd_merge, check=True, capture_output=True)
print(f"  Final video: {FINAL_OUTPUT}")
```

#### 執行

```bash
cd "generated/<專案名稱>"
python build_audio.py
```

#### edge-tts 注意事項

- 若系統無 `edge-tts`，先安裝：`pip install edge-tts`
- 執行時若遇到 `UnicodeEncodeError: 'cp950'`，先設定編碼：
  ```powershell
  $env:PYTHONIOENCODING='utf-8'; python build_audio.py
  ```
- **支援的語音（實際可用清單，以 `edge-tts --list-voices` 為準）：**

  | 語音 | 性別 | 說明 |
  |:----|:----:|:------|
  | `zh-TW-HsiaoChenNeural` | 女 | 自然親切 ← **推薦** |
  | `zh-TW-HsiaoYuNeural` | 女 | 活潑年輕 |
  | `zh-TW-YunJheNeural` | 男 | ⚠️ **edge-tts 服務端已損壞**，長文字會回傳 `NoAudioReceived`，不建議使用 |
  | `zh-CN-YunxiNeural` | 男 | 活潑陽光（中國口音），唯一可用的中文男聲替代方案 |

- `--rate +25%` 讓語速加快，但**某些語音不支援 `--rate`**（如 YunJheNeural）。每個場景可獨立設定 rate：
  ```python
  # 支援 rate 的語音
  (0.3, "文字", "zh-TW-HsiaoChenNeural", "+25%"),
  # 不支援 rate 的語音用空字串
  (7.3, "文字", "zh-TW-YunJheNeural", ""),
  ```

---

## 替代工作流程（ffmpeg 直算 + PIL 字幕）

當需求為「純圖片 + 字幕 + 旁白」（無 GSAP 動畫需求）時，可使用 `build.py` 以 ffmpeg + PIL/Pillow 直算。此流程**不需要 hyperframes**。

流程與舊版相同（參見下方歷史存檔），核心差異：
- 每場景獨立 `seg{i}.mp4` + `seg{i}.wav`
- 最後 concat 為完整影片
- 字幕使用 Pillow `ImageDraw.text` 繪製

---

## 注意事項 / 疑難排解

| 問題 | 解法 |
|------|------|
| `PowerShell execution policy` 阻擋 npm | 使用 `npm.cmd` / `npx.cmd` 而非 `npm` / `npx` |
| **算繪出來只有 7.5 秒（或只抓到第一場景）** | ❌ 不要用多個 `<section data-composition-id>`。改用**單一 section**，data-duration=總秒數，場景用 div.scene 分層。 |
| **`staticDuration` 不等於總長** | 檢查 `data-duration` 是否設為總秒數，且 `window.__timelines["root"]` key 是否為 "root"。 |
| **算繪出來全黑（427KB 左右）** | `window.__timelines` 格式錯誤。確認是物件 `{ root: tl }` 且 timeline 有 `paused: true`。 |
| **`[HF] Master timeline ready` 沒出現** | 改用新版後此訊息不再出現。改檢查 `[INFO] Compiled composition metadata` 中的 `staticDuration`。 |
| **`Sub-composition timelines not registered`** | `window.__timelines` 的 key 必須與 `data-composition-id` 一致（都用 "root"）。 |
| **`repeat: -1` 報錯** | GSAP 無限循環破壞 deterministic capture。改用有限次數，例如場景剩餘 5 秒、週期 1.6 秒 → `repeat: Math.floor(5/1.6) - 1` 即 `repeat: 2`。 |
| **edge-tts `NoAudioReceived`** | 該語音在服務端已損壞（如 `zh-TW-YunJheNeural`）。改用其他語音或分段生成短句子。 |
| **`UnicodeEncodeError: 'cp950'`** | Windows 編碼問題。執行前加上 `$env:PYTHONIOENCODING='utf-8'`。 |
| **Google Fonts 外部資源警告** | HyperFrames compile 會自動 injected @font-face，可忽略 lint 警告。 |
| `Not a directory` 錯誤 | render 的第一個參數必須是目錄，不是 HTML 檔案路徑 |
| 原始渲染影片全長正確但中間有跳格 | 場景間的 pause 期間無動畫 → GSAP 會停在最後狀態，屬正常現象 |
| `[in#7] Error opening input file` | build_audio.py 執行目錄不對，使用 `workdir` 參數或絕對路徑 |
| Chrome headless shell 快取 | 預設在 `C:\Users\d8557\.cache\hyperframes\`，可刪除強制重新算繪 |
| 不要在 HTML 內放 `<audio>` | HyperFrames screenshot capture 不支援音訊，一律後製混音 |
