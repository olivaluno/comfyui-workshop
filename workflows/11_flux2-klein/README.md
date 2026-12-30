# 11 · FLUX.2 Klein

A compact model for generating and editing. The 4B version is the best start for most laptops. This is the model some course files called "Flux Mini".

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [a_text-to-image_klein-4b_windows-nvidia.json](a_text-to-image_klein-4b_windows-nvidia.json) | Windows (NVIDIA) |
| [b_edit-image_klein-4b_windows-nvidia.json](b_edit-image_klein-4b_windows-nvidia.json) | Windows (NVIDIA) |
| [c_combine-two-images_klein-4b_windows-nvidia.json](c_combine-two-images_klein-4b_windows-nvidia.json) | Windows (NVIDIA) |
| [d_inpaint-with-mask_klein-4b_windows-nvidia.json](d_inpaint-with-mask_klein-4b_windows-nvidia.json) | Windows (NVIDIA) |
| [e_base-model_klein-4b_windows-nvidia.json](e_base-model_klein-4b_windows-nvidia.json) | Windows (NVIDIA) |
| [f_base-model_klein-9b_windows-nvidia.json](f_base-model_klein-9b_windows-nvidia.json) | Windows (NVIDIA) |
| [a_text-to-image_klein-4b_mac-gguf.json](a_text-to-image_klein-4b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [b_edit-image_klein-4b_mac-gguf.json](b_edit-image_klein-4b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [c_combine-two-images_klein-4b_mac-gguf.json](c_combine-two-images_klein-4b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [d_inpaint-with-mask_klein-4b_mac-gguf.json](d_inpaint-with-mask_klein-4b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [e_base-model_klein-4b_mac-gguf.json](e_base-model_klein-4b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [f_base-model_klein-9b_mac-gguf.json](f_base-model_klein-9b_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [a_text-to-image_klein-4b_mac-native.json](a_text-to-image_klein-4b_mac-native.json) | Mac, native (32 GB or more) |
| [b_edit-image_klein-4b_mac-native.json](b_edit-image_klein-4b_mac-native.json) | Mac, native (32 GB or more) |
| [c_combine-two-images_klein-4b_mac-native.json](c_combine-two-images_klein-4b_mac-native.json) | Mac, native (32 GB or more) |
| [d_inpaint-with-mask_klein-4b_mac-native.json](d_inpaint-with-mask_klein-4b_mac-native.json) | Mac, native (32 GB or more) |
| [e_base-model_klein-4b_mac-native.json](e_base-model_klein-4b_mac-native.json) | Mac, native (32 GB or more) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/desert_road.png](input/desert_road.png)
- [input/desert_road_masked.png](input/desert_road_masked.png)
- [input/red_drink.png](input/red_drink.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **11** for files a to d, **11e** for file e, **11f** for file f. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows and Mac**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux2-vae.safetensors](https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors) | `models/vae` | 0.34 GB | [see model page](https://huggingface.co/Comfy-Org/flux2-dev) |

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8/resolve/main/flux-2-klein-4b-fp8.safetensors) | `models/diffusion_models` | 4.07 GB | [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8) |
| [qwen_3_4b.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors) | `models/text_encoders` | 8.04 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/z_image_turbo) |
| [flux-2-klein-base-4b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8/resolve/main/flux-2-klein-base-4b-fp8.safetensors) | `models/diffusion_models` | 4.09 GB | [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8) |
| [flux-2-klein-base-9b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8/resolve/main/flux-2-klein-base-9b-fp8.safetensors) | `models/diffusion_models` | 9.57 GB | [FLUX Non-Commercial (login needed)](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8) |
| [qwen_3_8b_fp8mixed.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-9B/resolve/main/split_files/text_encoders/qwen_3_8b_fp8mixed.safetensors) | `models/text_encoders` | 8.66 GB | [FLUX Non-Commercial](https://huggingface.co/Comfy-Org/flux2-klein-9B) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF/resolve/main/flux-2-klein-4b-Q4_K_M.gguf) | `models/unet` | 2.60 GB | [Apache 2.0](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF) |
| [Qwen3-4B-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q4_K_M.gguf) | `models/text_encoders` | 2.50 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen3-4B-GGUF) |
| [flux-2-klein-base-4b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-base-4B-GGUF/resolve/main/flux-2-klein-base-4b-Q4_K_M.gguf) | `models/unet` | 2.42 GB | [Apache 2.0](https://huggingface.co/unsloth/FLUX.2-klein-base-4B-GGUF) |
| [flux-2-klein-base-9b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-base-9B-GGUF/resolve/main/flux-2-klein-base-9b-Q4_K_M.gguf) | `models/unet` | 5.91 GB | [FLUX Non-Commercial](https://huggingface.co/unsloth/FLUX.2-klein-base-9B-GGUF) |
| [Qwen3-8B-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen3-8B-GGUF/resolve/main/Qwen3-8B-Q4_K_M.gguf) | `models/text_encoders` | 5.03 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen3-8B-GGUF) |

**Mac, native (32 GB or more)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-4B/resolve/main/split_files/diffusion_models/flux-2-klein-4b.safetensors) | `models/diffusion_models` | 7.75 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux2-klein-4B) |
| [qwen_3_4b.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors) | `models/text_encoders` | 8.04 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/z_image_turbo) |
| [flux-2-klein-base-4b.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-4B/resolve/main/split_files/diffusion_models/flux-2-klein-base-4b.safetensors) | `models/diffusion_models` | 7.75 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux2-klein-4B) |

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

The 9B model is a **gated** download: sign in to Hugging Face and accept the licence on the [model page](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8) first.

## Try this

- Do the same edit with file b and with lesson 10.
- Paint your own mask in file d.
- Compare the 4-step model (a) with the base model (e).

[Back to the overview](../../README.md)
