# تنضيف الصوت بـ FFmpeg

كل الأوامر دي بتشتغل في **"Command Prompt"** جوه مجلد الملف.

## ١. ضبط مستوى الصوت (أهم خطوة)

```
ffmpeg -i in.mp3 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a libmp3lame -qscale:a 4 out.mp3
```

`-16` هو المستوى المناسب لليوتيوب والتيك توك. لو الصوت عالي أو واطي عن كده، غيّر الرقم بس.

## ٢. تقليل الضوضاء

```
ffmpeg -i in.mp3 -af "highpass=f=90,lowpass=f=12000,afftdn=nf=-25" out.mp3
```

## ٣. إزالة الصمت من التسجيل

```
ffmpeg -i in.mp3 -af "silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-40dB" out.mp3
```

## ٤. استخراج الصوت من فيديو (بجودة عالية للتفريغ)

```
ffmpeg -i video.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 voice.wav
```

## ٥. فصل الصوت عن الموسيقى (Demucs)

```
pip install demucs
demucs --two-stems=vocals song.mp3
```

هتلاقي مجلد `separated` فيه `vocals.wav` (الصوت) و`no_vocals.wav` (الموسيقى).

## ٦. خفض الموسيقى تحت الكلام

```
ffmpeg -i voice.mp3 -i music.mp3 -filter_complex "[1:a]volume=0.15[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0" mix.mp3
```

## الترتيب الصح

١ (المستوى) ثم ٢ (الضوضاء) ثم ٣ (الصمت). لو عكست الترتيب، الضوضاء هتترفع مع الصوت.
