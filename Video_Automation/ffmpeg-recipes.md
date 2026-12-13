# أوامر المونتاج الجاهزة

كل الأوامر دي بتشتغل في **"Command Prompt"** جوه المجلد اللي فيه الفيديو. غيّر `input.mp4` لاسم ملفك.

## ١. تحويل فيديو عادي لشورت عمودي

```
ffmpeg -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy short.mp4
```

## ٢. قص من الثانية ١٠ لمدة ٣٠ ثانية

```
ffmpeg -ss 00:00:10 -i input.mp4 -t 30 -c copy cut.mp4
```

## ٣. حرق الترجمة على الفيديو

```
ffmpeg -i input.mp4 -vf "subtitles=ar.srt:force_style='FontName=Cairo,FontSize=22,PrimaryColour=&H00FFFFFF'" -c:a copy subbed.mp4
```

## ٤. دمج أكتر من فيديو

1. اعمل ملف اسمه `list.txt` فيه السطور دي:

```
file 'part1.mp4'
file 'part2.mp4'
file 'part3.mp4'
```

2. شغّل:

```
ffmpeg -f concat -safe 0 -i list.txt -c copy final.mp4
```

## ٥. ضغط الفيديو من غير ما تخسر جودة

```
ffmpeg -i input.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k small.mp4
```

`-crf` من ١٨ (أعلى جودة) لـ ٢٨ (أصغر حجم). ابدأ بـ ٢٣.

## ٦. صورة مصغّرة من الفيديو

```
ffmpeg -ss 00:00:03 -i input.mp4 -frames:v 1 -q:v 2 thumb.jpg
```

## ٧. تسريع الفيديو والصوت

```
ffmpeg -i input.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" fast.mp4
```

## ٨. إضافة موسيقى خلفية هادية

```
ffmpeg -i input.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first" -c:v copy withmusic.mp4
```

## ٩. إزالة الصمت من الفيديو (auto-editor)

```
pip install auto-editor
auto-editor input.mp4
```

هتلاقي ملف جديد اسمه `input_ALTERED.mp4` فيه الكلام بس.

## ١٠. تحويل مقطع لجيف

```
ffmpeg -i input.mp4 -vf "fps=12,scale=480:-1" -t 5 out.gif
```

## لو الأمر رفض يشتغل

- `Invalid argument`: في علامة تنصيص ناقصة. الأوامر اللي فيها `"` لازم تتنسخ كلها مرة واحدة.
- `No such file`: اسم الملف غلط أو أنت مش في نفس المجلد.
- `Unknown encoder`: نسخة FFmpeg قديمة. حدّثها من `https://ffmpeg.org/download.html`.
