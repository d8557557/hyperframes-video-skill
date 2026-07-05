# 🎬 範例影片腳本 — 書店缺貨道歉影片

> 用於 hyperframes-video 技能的腳本規劃參考。總長 25 秒，直式 1080×1920，30fps。

---

## 腳本總覽

| 項目 | 內容 |
|------|------|
| 主題 | 書店缺貨道歉 + 補償禮物 |
| 總長 | 25 秒 |
| 場景數 | 3 個 |
| 規格 | 1080×1920, 30fps |
| BGM 風格 | 輕快溫暖 |
| 口白語音 | zh-TW-HsiaoChenNeural（台灣女聲） |

---

## 場景細部規劃

### 場景 1（0.0〜6.3s，pause 1.5s）

| 項目 | 內容 |
|------|------|
| **時間** | 0.0s — 6.3s（dur: 5.7s + pause: 1.5s → 實際結束 7.8s） |
| **背景圖描述** | 書店貨架一角，漫畫區缺貨空架，暖黃燈光，些微昏暗，木質書架 |
| **口白文字**（20 字） | 「親愛的～你訂的那本《進擊的薯片》目前缺貨中⋯⋯」 |
| **畫面文字（標題）** | 親愛的～ |
| **畫面文字（內文）** | 你訂的那本《進擊的薯片》<br>目前缺貨中⋯⋯ |

### 場景 2（7.8〜12.3s，pause 1.5s）

| 項目 | 內容 |
|------|------|
| **時間** | 7.8s — 12.3s（dur: 3.0s + pause: 1.5s → 實際結束 13.8s） |
| **背景圖描述** | 可愛店員抱著一疊書，不好意思的表情，溫暖色調 |
| **口白文字**（8 字） | 「不好意思！讓你等了那麼久⋯⋯」 |
| **畫面文字（標題）** | 不好意思！ |
| **畫面文字（內文）** | 讓你等了那麼久⋯⋯ |

### 場景 3（13.8〜25.0s，dur 含 pause）

| 項目 | 內容 |
|------|------|
| **時間** | 13.8s — 25.0s（dur: 11.2s） |
| **背景圖描述** | 一份精美包裝的禮物放在桌上，暖色燈光，背景有書店書架模糊散景 |
| **口白文字**（14 字） | 「為了補償你，我們準備了一份小禮物！」 |
| **畫面文字（標題）** | 為了補償你 |
| **畫面文字（內文）** | 我們準備了一份小禮物 🎁 |

---

## 時間軸總整理

```
00.0s ────── 場景 1 開始（文字滑入）
00.3s ────── 標題動畫開始
00.7s ────── 內文動畫開始
06.0s ────── 場景 1 淡出
06.5s ────── 場景 2 顯示
06.8s ────── 場景 2 標題滑入
07.2s ────── 場景 2 內文滑入
12.0s ────── 場景 2 淡出
12.5s ────── 場景 3 顯示
12.8s ────── 場景 3 標題滑入
13.2s ────── 場景 3 內文滑入
25.0s ────── 結束
```

---

## 對應的 TTS 設定

```python
scenes = [
    (0.3,
     "親愛的～你訂的那本《進擊的薯片》目前缺貨中⋯⋯",
     "zh-TW-HsiaoChenNeural",
     "+25%"),

    (6.8,
     "不好意思！讓你等了那麼久⋯⋯",
     "zh-TW-HsiaoChenNeural",
     "+25%"),

    (12.8,
     "為了補償你，我們準備了一份小禮物！",
     "zh-TW-HsiaoChenNeural",
     "+25%"),
]
```

---

## 對應的生圖 Prompt

### 場景 1 背景
> A cozy corner of a bookstore, manga section with empty shelves, warm yellow lighting, slightly dim, wooden bookshelves, some scattered books, nostalgic atmosphere, photorealistic

### 場景 2 背景
> A cute bookstore clerk holding a stack of books, apologetic expression, warm tone, soft lighting, cozy atmosphere, photorealistic, portrait composition

### 場景 3 背景
> A beautifully wrapped gift box on a wooden table, warm spotlight, bookstore shelf bokeh background, elegant wrapping paper with ribbon, soft golden hour lighting, photorealistic
