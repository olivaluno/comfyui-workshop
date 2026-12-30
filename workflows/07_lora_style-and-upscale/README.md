# 07 · LoRAs, upscaling and refining

Add style and detail to a checkpoint, then bring the image to 1024 px. Three workflows: **a** combines LoRAs, **b** adds an upscale and a second pass, **c** refines an image you already have.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [a_lora_artek-stool.json](a_lora_artek-stool.json) | Windows + Mac |
| [b_lora_upscale-and-refine.json](b_lora_upscale-and-refine.json) | Windows + Mac |
| [c_upscale-and-refine-image.json](c_upscale-and-refine-image.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/stool.png](input/stool.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **07**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [v1-5-pruned-emaonly-fp16.safetensors](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive/resolve/main/v1-5-pruned-emaonly-fp16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive) |
| [Hyper-SD15-8steps-lora.safetensors](https://huggingface.co/ByteDance/Hyper-SD/resolve/main/Hyper-SD15-8steps-lora.safetensors) | `models/loras` | 0.27 GB | [see model page](https://huggingface.co/ByteDance/Hyper-SD) |
| [artek_5400_lora.safetensors](https://civitai.com/api/download/models/40946) | `models/loras` | 0.04 GB | [see model page](https://civitai.com/models/34670) |
| [add_detail.safetensors](https://civitai.com/api/download/models/62833) | `models/loras` | 0.04 GB | [see model page](https://civitai.com/models/58390) |
| [DreamShaper_8_pruned.safetensors](https://huggingface.co/Lykon/DreamShaper/resolve/main/DreamShaper_8_pruned.safetensors) | `models/checkpoints` | 2.13 GB | [see model page](https://huggingface.co/Lykon/DreamShaper) |
| [ghibli_style_offset.safetensors](https://civitai.com/api/download/models/7657) | `models/loras` | 0.15 GB | [see model page](https://civitai.com/models/6526) |
| [RealESRGAN_x4plus.safetensors](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged/resolve/main/RealESRGAN_x4plus.safetensors) | `models/upscale_models` | 0.07 GB | [BSD-3-Clause](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged) |

The Civitai links may ask you to sign in.

## Try this

- Bypass one LoRA at a time.
- Set the detail LoRA to -2, 0 and 2.

[Back to the overview](../../README.md)
