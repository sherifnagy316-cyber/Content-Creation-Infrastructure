# ابدأ من هنا

الطريق الأسهل: تشتغل من المتصفح من غير أي تثبيت. لو عايز الأدوات على جهازك، انزل للجزء اللي تحت.

## الطريقة الأولى: من المتصفح (أنصح بيها في الأول)

1. افتح `https://colab.research.google.com`
2. اضغط **"New notebook"**.
3. في الخانة اللي فيها كود، الصق السطر ده واضغط **"Run"** (المثلث اللي على الشمال):

```
!pip install faster-whisper moviepy rembg
```

4. استنى لحد ما الكتابة تخلص، وبعدها ابدأ تشغّل أوامر `Video_Automation` و`Audio` من نفس الصفحة.

## الطريقة التانية: على ويندوز

1. نزّل **Python** من `https://www.python.org/downloads/` وعلّم علامة **"Add python.exe to PATH"** قبل ما تدوس **"Install Now"**.
2. افتح **"Command Prompt"** من قايمة Start.
3. اكتب الأمر ده واضغط Enter:

```
winget install Gyan.FFmpeg
```

4. اكتب الأمر ده واستنى يخلص:

```
pip install faster-whisper moviepy rembg
```

5. عشان تتأكد إن FFmpeg اشتغل، اكتب:

```
ffmpeg -version
```

لو ظهرت أرقام إصدار يبقى تمام.

## أول تجربة في ٥ دقايق

1. حط أي فيديو عندك في مجلد فاضي، وسمّيه `input.mp4`.
2. افتح **"Command Prompt"** جوه نفس المجلد (اكتب في شريط العنوان `cmd` واضغط Enter).
3. شغّل الأمر ده:

```
ffmpeg -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy short.mp4
```

4. هتلاقي ملف جديد اسمه `short.mp4` جاهز للنشر.

## لو حصلت مشكلة

- `ffmpeg: command not found`: FFmpeg مش متثبت أو المسار مش مظبوط. اقفل النافذة وافتحها تاني بعد التثبيت.
- `pip: command not found`: Python مش متثبت صح. رجع للخطوة ١ وتأكد من علامة PATH.
- أي رسالة تانية: انسخ آخر ٣ سطور من الرسالة وابعتهم، وأنا أقولك الحل.
