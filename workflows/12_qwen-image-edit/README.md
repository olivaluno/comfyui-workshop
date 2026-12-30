# 12 · Edit images with Qwen-Image-Edit 2509

A large editing model. It is good at precise changes and accepts up to three images.

## Files

| Workflow | Computer |
|---|---|
| [qwen-image-edit_windows-nvidia.json](qwen-image-edit_windows-nvidia.json) | Windows (NVIDIA) |
| [qwen-image-edit_mac-gguf.json](qwen-image-edit_mac-gguf.json) | Mac, GGUF (M1 or newer) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/red_drink.png](input/red_drink.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **12**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows and Mac**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors) | `models/vae` | 0.25 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |
| [Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors](https://huggingface.co/lightx2v/Qwen-Image-Lightning/resolve/main/Qwen-Image-Edit-2509/Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors) | `models/loras` | 0.85 GB | [Apache 2.0](https://huggingface.co/lightx2v/Qwen-Image-Lightning) |

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [qwen_image_edit_2509_fp8_e4m3fn.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/resolve/main/split_files/diffusion_models/qwen_image_edit_2509_fp8_e4m3fn.safetensors) | `models/diffusion_models` | 20.43 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI) |
| [qwen_2.5_vl_7b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | `models/text_encoders` | 9.38 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [Qwen-Image-Edit-2509-Q4_K_S.gguf](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF/resolve/main/Qwen-Image-Edit-2509-Q4_K_S.gguf) | `models/unet` | 12.20 GB | [Apache 2.0](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF) |
| [Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf) | `models/text_encoders` | 4.68 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |
| [Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/mmproj-BF16.gguf) | `models/text_encoders` | 1.35 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |

**Only if you download by hand, check the file name:**
- `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf` arrives as `mmproj-BF16.gguf`. Then rename it to `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf`.

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

## Try this

- Turn the Lightning LoRA off, set 20 steps and CFG 4.
- Ask it to change text inside an image.

[Back to the overview](../../README.md)
