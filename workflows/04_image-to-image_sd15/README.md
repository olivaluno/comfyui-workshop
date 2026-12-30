# 04 · Image to image with SD 1.5

Start from your own picture. The **denoise** value decides how much of it survives.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [image-to-image_sd15.json](image-to-image_sd15.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/camel.png](input/camel.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **04**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [DreamShaper_8_pruned.safetensors](https://huggingface.co/Lykon/DreamShaper/resolve/main/DreamShaper_8_pruned.safetensors) | `models/checkpoints` | 2.13 GB | [see model page](https://huggingface.co/Lykon/DreamShaper) |
| [Hyper-SD15-8steps-lora.safetensors](https://huggingface.co/ByteDance/Hyper-SD/resolve/main/Hyper-SD15-8steps-lora.safetensors) | `models/loras` | 0.27 GB | [see model page](https://huggingface.co/ByteDance/Hyper-SD) |

## Try this

- Run denoise 0.3, 0.6 and 0.9 with the same seed.
- Use a sketch or a photo of a paper model as input.

[Back to the overview](../../README.md)
