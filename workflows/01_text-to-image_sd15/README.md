# 01 · Text to image with SD 1.5

The smallest complete workflow. Learn the six nodes that every image workflow is built from.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [text-to-image_sd15.json](text-to-image_sd15.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **01**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [v1-5-pruned-emaonly-fp16.safetensors](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive/resolve/main/v1-5-pruned-emaonly-fp16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive) |

## Try this

- Run the same prompt with three different seeds.
- Set steps to 5, 20 and 40. When does it stop getting better?
- Set the size to 1024 × 1024 and see what breaks.

[Back to the overview](../../README.md)
