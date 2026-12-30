# How to download models

There are three ways. The first one is the easiest.

## 1. The download script, for all files

The script in [`download-models`](../download-models/) asks for your lesson numbers and does the rest. It works for `.safetensors` **and** `.gguf` files, on Windows and Mac. Start it as described [there](../download-models/README.md).

## 2. Inside ComfyUI, for `.safetensors` files

1. Open a workflow. If models are missing, ComfyUI shows a warning.
2. Click **View details**. You see the list **Missing Models**.
3. Click **Download all**, or **Download** next to one file.
4. When everything is there, click the refresh symbol next to *Missing Models*.

**ComfyUI Desktop** puts each file into the right folder with the right name. If you use ComfyUI **in a browser**, the file goes to your *Downloads* folder. Move it to the folder shown under its name.

ComfyUI lists missing `.gguf` files too, but has **no download button** for them.

## 3. By hand

1. Click the link in the **START HERE** note of the workflow, or in the README of the lesson.
2. Move the file to the folder named next to the link, for example `models/unet`. Where is that? [Mac](setup-mac.md#4-know-your-folders), [Windows](setup-windows.md#3-know-your-folders).
3. Press **R** in ComfyUI to refresh the lists.

Two files change their name when you download them by hand. **Rename them:**
- `diffusion_pytorch_model.safetensors` → `FLUX.1-Turbo-Alpha.safetensors`
- `mmproj-BF16.gguf` → `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf`

## Login needed

**FLUX.2 Klein 9B, Windows version:** no script can download this for you. Sign in to Hugging Face, accept the licence on the [model page](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8) and download the file there. Put it in `models/diffusion_models`.
