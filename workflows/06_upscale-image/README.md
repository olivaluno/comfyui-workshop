# 06 · Upscale with a model

A small model turns a low-resolution image into a larger one.

## Files

| Workflow | Computer |
|---|---|
| [upscale-image.json](upscale-image.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/camel.png](input/camel.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **06**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [RealESRGAN_x4plus.safetensors](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged/resolve/main/RealESRGAN_x4plus.safetensors) | `models/upscale_models` | 0.07 GB | [BSD-3-Clause](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged) |

## Try this

- Compare the model result with the plain ×4 version.
- Try another model from [OpenModelDB](https://openmodeldb.info/).

[Back to the overview](../../README.md)
