# ALAD PRO — System Audio Edition

Flutter app with native Android Audio Playback Capture.

## Build
1. Upload the repository contents to GitHub.
2. Run the `Build ALAD PRO APK` workflow.
3. Download the `ALAD-PRO-APK` artifact.

## Current implementation
- Captures eligible playback audio from other apps using Android AudioPlaybackCapture.
- Android shows its system MediaProjection consent dialog before capture.
- Android requires the RECORD_AUDIO permission for playback capture; the implementation reads playback output only and does not create a microphone input stream.
- Captured audio is sent in 5-second WAV chunks to Gemini for Arabic translation.
- Supports Modern Standard Arabic and Iraqi Arabic output.
- Manual English text translation is also available.

## Requirements and limitations
- Android 10 (API 29) or newer.
- The source app must allow audio playback capture. Some apps (including protected/DRM content or apps opting out) cannot be captured.
- The user must approve Android's screen/audio capture consent each time.
- Gemini API key and internet connection are required.
- Whisper, Parakeet, and Zipformer are not integrated in this build; selecting them does not switch the active transcription engine.
- This implementation is chunk-based and is not guaranteed to be zero-latency.
