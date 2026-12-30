# 09 · Text to image with FLUX.1 schnell

A large text-to-image model that needs only 4 steps.

## Files

| Workflow | Computer |
|---|---|
| [flux-schnell_windows-nvidia.json](flux-schnell_windows-nvidia.json) | Windows (NVIDIA) |
| [flux-schnell_mac-gguf.json](flux-schnell_mac-gguf.json) | Mac, GGUF (M1 or newer) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **09**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux1-schnell-fp8.safetensors](https://huggingface.co/Comfy-Org/flux1-schnell/resolve/main/flux1-schnell-fp8.safetensors) | `models/checkpoints` | 17.24 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux1-schnell) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux1-schnell-Q4_K_S.gguf](https://huggingface.co/city96/FLUX.1-schnell-gguf/resolve/main/flux1-schnell-Q4_K_S.gguf) | `models/unet` | 6.78 GB | [Apache 2.0](https://huggingface.co/city96/FLUX.1-schnell-gguf) |
| [clip_l.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors) | `models/text_encoders` | 0.25 GB | [Apache 2.0](https://huggingface.co/comfyanonymous/flux_text_encoders) |
| [t5-v1_1-xxl-encoder-Q4_K_M.gguf](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf/resolve/main/t5-v1_1-xxl-encoder-Q4_K_M.gguf) | `models/text_encoders` | 2.90 GB | [Apache 2.0](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf) |
| [ae.safetensors](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors) | `models/vae` | 0.34 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged) |

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

## Try this

- Reuse a prompt from lesson 01 and compare.
- Write one very long prompt with exact positions of objects.

[Back to the overview](../../README.md)
