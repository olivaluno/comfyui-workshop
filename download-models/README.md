# Download the models

This script downloads the models for the lessons you choose and puts them into your ComfyUI folder. Install ComfyUI Desktop first ([Windows](../docs/setup-windows.md), [Mac](../docs/setup-mac.md)) and open it once.

## Start it on Windows

1. Unzip the course files. The script does not work inside the ZIP.
2. Double-click `download-models_windows.bat`.
3. Does Windows show a blue warning? Click **More info** → **Run anyway**.

## Start it on a Mac

1. Open the app **Terminal**.
2. Type `bash` and a space. Do not press Enter yet.
3. Drag `download-models_mac.command` from the Finder into the Terminal window.
4. Press Enter.

Double-clicking the file usually does not work, because macOS blocks scripts from the internet.

## Answer the questions

1. **Models folder:** press Enter if the folder shown is right.
2. **Windows only:** how much graphics memory you have.
3. **Lessons:** type the numbers, for example `01 04 11`. The list shows how much each lesson has to download.
4. **Lesson 11 on a Mac:** GGUF or native. Take GGUF if you are not sure.

Then wait. Large models take a while: 10 GB need about 15 minutes at 100 Mbit/s.

When it is finished, press **R** in ComfyUI.

## Good to know

- **You can stop at any time** with Ctrl + C. Start again and it continues where it stopped.
- Files you already have are not downloaded again.
- Every file is checked after the download. Damaged files are removed.
- The script never deletes or changes your other models.

## For teachers

Without questions, for example to prepare a computer lab:

```bash
bash download-models_mac.command --lessons 01 04 11
```

`--dry-run` only shows what is missing. `--models-dir` sets another folder. On Windows, use `download-models_windows.bat` with the same options.

All links, sizes and checksums are in [`models.json`](models.json).
