# 14 · Train your own LoRA

Teach SD 1.5 a style or subject from 10 to 20 images. File **a** trains, file **b** uses the result.

## Files

| Workflow | Computer |
|---|---|
| [a_train-lora_sd15.json](a_train-lora_sd15.json) | Windows + Mac |
| [b_use-your-lora_sd15.json](b_use-your-lora_sd15.json) | Windows + Mac |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **14**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

| File | Put it in | Size | Licence |
|---|---|---|---|
| [DreamShaper_8_pruned.safetensors](https://huggingface.co/Lykon/DreamShaper/resolve/main/DreamShaper_8_pruned.safetensors) | `models/checkpoints` | 2.13 GB | [see model page](https://huggingface.co/Lykon/DreamShaper) |

## Before you train

- Use only images you have the rights to.
- Ask people before you train on photos of them.
- Do a test run with 10 steps first. It shows quickly whether everything works.

## Try this

- Train 250 and 1000 steps on the same images.
- Try your LoRA at strength 0.5, 1 and 1.5.

[Back to the overview](../../README.md)
