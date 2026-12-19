# NIVAS PUZZLE MASTER 100

A portrait, full-screen sliding-number puzzle made with Python and Pygame.

## Files
- `main.py` — complete game source code.
- `buildozer.spec` — Android APK build configuration.
- `.github/workflows/android.yml` — GitHub Actions workflow to build a debug APK.
- `requirements.txt` — Python dependency for local testing.

## Run on a computer
```bash
python -m pip install -r requirements.txt
python main.py
```

## Build APK on GitHub
1. Create a GitHub repository named **NIVAS-PUZZLE-MASTER-100**.
2. Upload all files and folders from this ZIP to the repository root. Keep `.github/workflows/android.yml` at exactly that path.
3. Open the repository's **Actions** tab.
4. Select **NIVAS PUZZLE MASTER 100 APK Build**.
5. Press **Run workflow** (or push a commit to `main`).
6. When the run succeeds, open the workflow run and download the artifact named **NIVAS-PUZZLE-MASTER-100-APK**.

## Important
This is a starter Android build configuration. Pygame/python-for-android compatibility can vary by Buildozer and Android toolchain versions. If the workflow fails, share the complete failed log so the exact failing dependency or SDK step can be corrected. A successful debug APK is not yet a Play Store release; Play Store publishing generally requires a signed Android App Bundle (AAB) and the current Play Console requirements.
