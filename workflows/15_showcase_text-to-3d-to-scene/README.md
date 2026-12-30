# 15 · Showcase: from text to 3D to scene

Everything together. You make an object, turn it into 3D, choose a view and place it in a new scene.

![Example images](preview.jpg)

## Files

| Workflow | Computer |
|---|---|
| [1_car_text-to-image.json](1_car_text-to-image.json) | Windows + Mac |
| [2_image-to-3d_triposplat.json](2_image-to-3d_triposplat.json) | Windows + Mac |
| [3_render-3d-view_mac-gguf.json](3_render-3d-view_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [3_render-3d-view_windows-nvidia.json](3_render-3d-view_windows-nvidia.json) | Windows (NVIDIA) |
| [4_forest_text-to-image.json](4_forest_text-to-image.json) | Windows + Mac |
| [5_combine-klein_mac-gguf.json](5_combine-klein_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [5_combine-klein_windows-nvidia.json](5_combine-klein_windows-nvidia.json) | Windows (NVIDIA) |
| [6_combine-qwen_mac-gguf.json](6_combine-qwen_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [6_combine-qwen_windows-nvidia.json](6_combine-qwen_windows-nvidia.json) | Windows (NVIDIA) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/car.png](input/car.png)
- [input/forest.png](input/forest.png)

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **15**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows and Mac**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [CyberRealistic_V9_FP16.safetensors](https://huggingface.co/cyberdelia/CyberRealistic/resolve/main/CyberRealistic_V9_FP16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/cyberdelia/CyberRealistic) |
| [triposplat_fp16.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/diffusion_models/triposplat_fp16.safetensors) | `models/diffusion_models` | 0.74 GB | [MIT](https://huggingface.co/VAST-AI/TripoSplat) |
| [dino_v3_vit_h.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/clip_vision/dino_v3_vit_h.safetensors) | `models/clip_vision` | 1.68 GB | [see model page](https://huggingface.co/VAST-AI/TripoSplat) |
| [triposplat_vae_decoder_fp16.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/vae/triposplat_vae_decoder_fp16.safetensors) | `models/vae` | 0.58 GB | [MIT](https://huggingface.co/VAST-AI/TripoSplat) |
| [flux2-vae.safetensors](https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors) | `models/vae` | 0.34 GB | [see model page](https://huggingface.co/Comfy-Org/flux2-dev) |
| [birefnet.safetensors](https://huggingface.co/Comfy-Org/BiRefNet/resolve/main/background_removal/birefnet.safetensors) | `models/background_removal` | 0.44 GB | [MIT](https://huggingface.co/Comfy-Org/BiRefNet) |
| [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors) | `models/vae` | 0.25 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |
| [Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors](https://huggingface.co/lightx2v/Qwen-Image-Lightning/resolve/main/Qwen-Image-Edit-2509/Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors) | `models/loras` | 0.85 GB | [Apache 2.0](https://huggingface.co/lightx2v/Qwen-Image-Lightning) |

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8/resolve/main/flux-2-klein-4b-fp8.safetensors) | `models/diffusion_models` | 4.07 GB | [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8) |
| [qwen_3_4b.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors) | `models/text_encoders` | 8.04 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/z_image_turbo) |
| [qwen_image_edit_2509_fp8_e4m3fn.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/resolve/main/split_files/diffusion_models/qwen_image_edit_2509_fp8_e4m3fn.safetensors) | `models/diffusion_models` | 20.43 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI) |
| [qwen_2.5_vl_7b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | `models/text_encoders` | 9.38 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF/resolve/main/flux-2-klein-4b-Q4_K_M.gguf) | `models/unet` | 2.60 GB | [Apache 2.0](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF) |
| [Qwen3-4B-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q4_K_M.gguf) | `models/text_encoders` | 2.50 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen3-4B-GGUF) |
| [Qwen-Image-Edit-2509-Q4_K_S.gguf](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF/resolve/main/Qwen-Image-Edit-2509-Q4_K_S.gguf) | `models/unet` | 12.20 GB | [Apache 2.0](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF) |
| [Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf) | `models/text_encoders` | 4.68 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |
| [Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/mmproj-BF16.gguf) | `models/text_encoders` | 1.35 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |

**Only if you download by hand, check the file name:**
- `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf` arrives as `mmproj-BF16.gguf`. Then rename it to `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf`.

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

## Order

1. Make an object with `1_car`.
2. Turn it into 3D with `2_image-to-3d`.
3. Render the 3D view with `3_render`.
4. Make a background with `4_forest`.
5. Put both together with `5_combine-klein`.
6. Compare with `6_combine-qwen`.

## Try this

- Replace the car with an object from your own project.
- Use one 3D model for three images from different angles.

[Back to the overview](../../README.md)
