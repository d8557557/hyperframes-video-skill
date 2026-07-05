#!/usr/bin/env python3
"""
build_audio.py — HyperFrames 影片音訊後製管線模板

功能：
1. edge-tts 生成每場景口白（支援多語音 + 加速）
2. 下載免費 BGM（SoundHelix）
3. ffmpeg adelay + amix 混合所有音軌
4. 與無聲影片合併為最終 MP4
"""

import asyncio
import subprocess
import os
import shutil
import tempfile

# ── 設定（請依專案修改） ──────────────────────────────
PROJ = os.path.dirname(os.path.abspath(__file__))
FFMPEG = shutil.which("ffmpeg") or r"C:\tools\ffmpeg\bin\ffmpeg.exe"
TOTAL_DURATION = 25       # 總秒數（與 index.html data-duration 一致）
OUTPUT_VIDEO = os.path.join(PROJ, "project.mp4")
FINAL_OUTPUT = os.path.join(PROJ, "project_final.mp4")

# ─── 場景口白設定 ───
# (start_sec, text, voice, rate)
# rate="" 表示不加速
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

TMP = tempfile.gettempdir()
BGM_URL = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"
BGM_PATH = os.path.join(TMP, "bgm.mp3")


# ─── 1. 生成 TTS ───
async def gen_tts():
    print("🎤 生成 TTS 口白...")
    for i, (start, text, voice, rate) in enumerate(scenes):
        out = os.path.join(TMP, f"voice{i}.mp3")
        cmd = ["edge-tts", "--voice", voice]
        if rate:
            cmd.extend(["--rate", rate])
        cmd.extend(["--text", text, "--write-media", out])
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"  ✅ voice{i}.mp3 done ({voice}, {len(text)} chars)")


# ─── 2. 下載 BGM ───
def download_bgm():
    if os.path.exists(BGM_PATH):
        print("  ⏭️  BGM 已存在，跳過下載")
        return
    print("🎵 下載 BGM...")
    subprocess.run(["curl.exe", "-Lo", BGM_PATH, BGM_URL],
                   check=True, capture_output=True)
    print("  ✅ BGM 下載完成")


# ─── 3. 混合音軌 ───
def mix_audio():
    print("🎛️  混合音軌...")

    # 建立 adelay filter
    adelay_filters = []
    for i, item in enumerate(scenes):
        start = item[0]
        delay_ms = int(start * 1000)
        adelay_filters.append(f"[{i+1}:a]adelay={delay_ms}:all=1[v{i}]")

    adelay_filter_str = "; ".join(adelay_filters)

    # 輸入檔案列表
    voice_inputs = []
    for i in range(len(scenes)):
        voice_path = os.path.join(TMP, f"voice{i}.mp3")
        voice_inputs.extend(["-i", voice_path])

    # BGM filter
    fade_start = max(0, TOTAL_DURATION - 1.5)
    bgm_filter = (
        f"[0:a]atrim=0:{TOTAL_DURATION},"
        f"afade=t=in:st=0:d=1.5,"
        f"afade=t=out:st={fade_start}:d=1.5,"
        f"volume=0.08[bgm]"
    )

    # amix filter
    amix_inputs = "[bgm]"
    for i in range(len(scenes)):
        amix_inputs += f"[v{i}]"

    total_inputs = len(scenes) + 1
    amix_filter = (
        f"{amix_inputs}amix=inputs={total_inputs}:"
        f"duration=first:dropout_transition={TOTAL_DURATION}"
    )

    filter_complex = f"{bgm_filter}; {adelay_filter_str}; {amix_filter}"

    cmd_mix = [
        FFMPEG, "-y",
        "-i", BGM_PATH,
    ] + voice_inputs + [
        "-filter_complex", filter_complex,
        "-ac", "2",
        os.path.join(TMP, "audio_mixed.wav"),
    ]
    subprocess.run(cmd_mix, check=True, capture_output=True)
    print("  ✅ 音軌混合完成")


# ─── 4. 合併影片 ───
def merge_video():
    print("🎬 合併最終影片...")
    cmd_merge = [
        FFMPEG, "-y",
        "-i", OUTPUT_VIDEO,
        "-i", os.path.join(TMP, "audio_mixed.wav"),
        "-map", "0:v",
        "-map", "1:a",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        FINAL_OUTPUT,
    ]
    subprocess.run(cmd_merge, check=True, capture_output=True)
    print(f"  ✅ 最終影片：{FINAL_OUTPUT}")


# ─── 主程式 ───
def main():
    print("=" * 50)
    print("🎬 HyperFrames 音訊後製管線")
    print("=" * 50)
    print(f"📂 專案目錄：{PROJ}")
    print(f"🎯 總時長：{TOTAL_DURATION}s")
    print(f"🎤 口白場景：{len(scenes)} 個")
    print()

    # 執行
    asyncio.run(gen_tts())
    print()
    download_bgm()
    print()
    mix_audio()
    print()
    merge_video()

    print()
    print("=" * 50)
    print(f"✅ 完成！輸出檔案：{FINAL_OUTPUT}")
    print("=" * 50)


if __name__ == "__main__":
    main()
