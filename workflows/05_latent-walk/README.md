# 05 · Latent walk

Move step by step from one image to another inside the latent space.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [latent-walk.json](latent-walk.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/portrait_a.png](input/portrait_a.png)
- [input/portrait_b.png](input/portrait_b.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **05**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [CyberRealistic_V9_FP16.safetensors](https://huggingface.co/cyberdelia/CyberRealistic/resolve/main/CyberRealistic_V9_FP16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/cyberdelia/CyberRealistic) |

## Try this

- Set the seed control to `randomize` and compare the flicker.
- Lower denoise to 0.4. The frames get softer. Why?

[Back to the overview](../../README.md)
