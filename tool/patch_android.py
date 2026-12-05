from pathlib import Path
import re

manifest = Path("android/app/src/main/AndroidManifest.xml")
text = manifest.read_text()
for permission in ["android.permission.INTERNET"]:
    tag = f'<uses-permission android:name="{permission}"/>'
    if permission not in text:
        pos = text.find(">")
        text = text[:pos+1] + "\n    " + tag + text[pos+1:]
# Android requires RECORD_AUDIO permission for AudioPlaybackCapture.
# The app captures playback output; it does not read microphone samples.
record_permission = '<uses-permission android:name="android.permission.RECORD_AUDIO"/>'
if "android.permission.RECORD_AUDIO" not in text:
    pos = text.find(">")
    text = text[:pos+1] + "\\n    " + record_permission + text[pos+1:]
manifest.write_text(text)

gradle = Path("android/app/build.gradle")
if gradle.exists():
    s = gradle.read_text()
    s = re.sub(r"minSdkVersion\s+\d+", "minSdkVersion 29", s)
    gradle.write_text(s)
elif Path("android/app/build.gradle.kts").exists():
    gradle = Path("android/app/build.gradle.kts")
    s = gradle.read_text()
    s = re.sub(r"minSdk\s*=\s*\d+", "minSdk = 29", s)
    gradle.write_text(s)
