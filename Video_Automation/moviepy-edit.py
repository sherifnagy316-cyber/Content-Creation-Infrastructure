# -*- coding: utf-8 -*-
# مونتاج بسيط بـ MoviePy.
# حط المقاطع في مجلد اسمه clips، ورتّبها بالأسماء: 01.mp4 و02.mp4 وهكذا.
# التشغيل: python moviepy-edit.py

import os
from moviepy.editor import VideoFileClip, concatenate_videoclips

CLIPS_DIR = "clips"
OUTPUT = "final.mp4"
TARGET_SIZE = (1080, 1920)  # مقاس الشورت


def load_clips():
    names = sorted(f for f in os.listdir(CLIPS_DIR) if f.lower().endswith(".mp4"))
    if not names:
        raise SystemExit("مفيش مقاطع في مجلد clips")
    clips = []
    for name in names:
        clip = VideoFileClip(os.path.join(CLIPS_DIR, name))
        clips.append(clip.resize(TARGET_SIZE))
        print(f"تم تحميل {name} ومدة {clip.duration:.1f} ثانية")
    return clips


def main():
    clips = load_clips()
    final = concatenate_videoclips(clips, method="compose")
    final.write_videofile(OUTPUT, codec="libx264", audio_codec="aac", fps=30)
    for clip in clips:
        clip.close()
    final.close()
    print(f"خلصنا: {OUTPUT}")


if __name__ == "__main__":
    main()
