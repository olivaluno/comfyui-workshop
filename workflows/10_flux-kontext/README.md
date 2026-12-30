# 10 · Edit images with FLUX.1 Kontext

Describe a change in words. Kontext can also take the style from a second image.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [flux-kontext_windows-nvidia.json](flux-kontext_windows-nvidia.json) | Windows (NVIDIA) |
| [flux-kontext_mac-gguf.json](flux-kontext_mac-gguf.json) | Mac, GGUF (M1 or newer) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/living_room.png](input/living_room.png)
- [input/sketch_style.png](input/sketch_style.png)

Both images were generated with AI. The sketch is based on the 3D model *Forest House* by [peachyroyalty](https://sketchfab.com/3d-models/forest-house-52429e4ef7bf4deda1309364a2cda86f), licence [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **10**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows and Mac**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [clip_l.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors) | `models/text_encoders` | 0.25 GB | [Apache 2.0](https://huggingface.co/comfyanonymous/flux_text_encoders) |
| [ae.safetensors](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors) | `models/vae` | 0.34 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged) |
| [FLUX.1-Turbo-Alpha.safetensors](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha/resolve/main/diffusion_pytorch_model.safetensors) | `models/loras` | 0.69 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha) |

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux1-dev-kontext_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/flux1-kontext-dev_ComfyUI/resolve/main/split_files/diffusion_models/flux1-dev-kontext_fp8_scaled.safetensors) | `models/diffusion_models` | 11.90 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/Comfy-Org/flux1-kontext-dev_ComfyUI) |
| [t5xxl_fp8_e4m3fn_scaled.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn_scaled.safetensors) | `models/text_encoders` | 5.16 GB | [Apache 2.0](https://huggingface.co/comfyanonymous/flux_text_encoders) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux1-kontext-dev-Q4_K_S.gguf](https://huggingface.co/QuantStack/FLUX.1-Kontext-dev-GGUF/resolve/main/flux1-kontext-dev-Q4_K_S.gguf) | `models/unet` | 6.80 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/QuantStack/FLUX.1-Kontext-dev-GGUF) |
| [t5-v1_1-xxl-encoder-Q4_K_M.gguf](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf/resolve/main/t5-v1_1-xxl-encoder-Q4_K_M.gguf) | `models/text_encoders` | 2.90 GB | [Apache 2.0](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf) |

**Only if you download by hand, check the file name:**
- `FLUX.1-Turbo-Alpha.safetensors` can arrive as `diffusion_pytorch_model.safetensors`. Then rename it to `FLUX.1-Turbo-Alpha.safetensors`.

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

## Try this

- Bypass the second image and ask for one simple change.
- Turn the Turbo LoRA off, set 20 steps and compare.

[Back to the overview](../../README.md)
