# تحويل النص لصوت (مجاني، على جهازك)

## Piper: الأصوات العربية

1. نزّل Piper من `https://github.com/OHF-Voice/piper1-gpl/releases` (اختار ملف ويندوز).
2. نزّل صوت عربي من `https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO`. فيه صوت `kareem` بجودتين (low وmedium)، وفيه أصوات `clartts`.
3. فك الضغط، وحط ملف الصوت (`.onnx`) وملف الإعدادات (`.onnx.json`) في نفس المجلد.
4. من **"Command Prompt"** في نفس المجلد، شغّل:

```
echo "أهلاً بيكم في قناة آدم وتيتا" | piper --model ar_JO-kareem-medium.onnx --output_file out.wav
```

5. هتلاقي `out.wav`. حوّله mp3 لو محتاج:

```
ffmpeg -i out.wav -codec:a libmp3lame -qscale:a 4 voice.mp3
```

## Kokoro: لو النص إنجليزي

```
pip install kokoro soundfile
```

```
python -c "from kokoro import KPipeline; import soundfile as sf; p=KPipeline(lang_code='a'); g,sr=p('Welcome back to the channel.', voice='af_heart'); sf.write('out.wav', list(g)[0], sr)"
```

## نصائح تخلي الصوت يبان طبيعي

- اقسم النص لجمل قصيرة، كل جملة في سطر، وسيب سطر فاضي بينهم. الصوت بيوقف وقفة طبيعية عند السطر الفاضي.
- متكتبش أرقام بصيغة أرقام لو الأداة بتنطقها غلط، اكتبها بالحروف.
- سرعة الكلام: من ٠.٩ لـ ١.١. أسرع من كده بيبقى مش مفهوم، وأبطأ بيبقى ممل.
- سجّل جملة واحدة زيادة في الأول، وامسحها بعدين، عشان تسمع الصوت قبل الشغل كله.

## لو الأداة نطقت كلمة غلط

بدّلها في النص بطريقة تتنطق صح، أو افصلها بحرف صغير. ده أسرع من إنك تدور على إعداد.
