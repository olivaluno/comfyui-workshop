# All models

You do not need all of these. Each lesson lists its own, and the [download script](../download-models/) gets them for you.

Files ending in `.gguf` are for Mac, and for Windows with little graphics memory. Image and video models with `fp8` in the name are for NVIDIA cards. `flux-2-klein-4b.safetensors` and `flux-2-klein-base-4b.safetensors` are the native files for Macs with 32 GB or more.

## Stable Diffusion 1.5

| File | Put it in | Size | Licence |
|---|---|---|---|
| [v1-5-pruned-emaonly-fp16.safetensors](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive/resolve/main/v1-5-pruned-emaonly-fp16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/Comfy-Org/stable-diffusion-v1-5-archive) |
| [DreamShaper_8_pruned.safetensors](https://huggingface.co/Lykon/DreamShaper/resolve/main/DreamShaper_8_pruned.safetensors) | `models/checkpoints` | 2.13 GB | [see model page](https://huggingface.co/Lykon/DreamShaper) |
| [CyberRealistic_V9_FP16.safetensors](https://huggingface.co/cyberdelia/CyberRealistic/resolve/main/CyberRealistic_V9_FP16.safetensors) | `models/checkpoints` | 2.13 GB | [CreativeML OpenRAIL-M](https://huggingface.co/cyberdelia/CyberRealistic) |
| [Hyper-SD15-8steps-lora.safetensors](https://huggingface.co/ByteDance/Hyper-SD/resolve/main/Hyper-SD15-8steps-lora.safetensors) | `models/loras` | 0.27 GB | [see model page](https://huggingface.co/ByteDance/Hyper-SD) |
| [artek_5400_lora.safetensors](https://civitai.com/api/download/models/40946) | `models/loras` | 0.04 GB | [see model page](https://civitai.com/models/34670) |
| [add_detail.safetensors](https://civitai.com/api/download/models/62833) | `models/loras` | 0.04 GB | [see model page](https://civitai.com/models/58390) |
| [ghibli_style_offset.safetensors](https://civitai.com/api/download/models/7657) | `models/loras` | 0.15 GB | [see model page](https://civitai.com/models/6526) |
| [RealESRGAN_x4plus.safetensors](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged/resolve/main/RealESRGAN_x4plus.safetensors) | `models/upscale_models` | 0.07 GB | [BSD-3-Clause](https://huggingface.co/Comfy-Org/Real-ESRGAN_repackaged) |

## FLUX.1 schnell and Kontext

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux1-schnell-fp8.safetensors](https://huggingface.co/Comfy-Org/flux1-schnell/resolve/main/flux1-schnell-fp8.safetensors) | `models/checkpoints` | 17.24 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux1-schnell) |
| [flux1-schnell-Q4_K_S.gguf](https://huggingface.co/city96/FLUX.1-schnell-gguf/resolve/main/flux1-schnell-Q4_K_S.gguf) | `models/unet` | 6.78 GB | [Apache 2.0](https://huggingface.co/city96/FLUX.1-schnell-gguf) |
| [flux1-dev-kontext_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/flux1-kontext-dev_ComfyUI/resolve/main/split_files/diffusion_models/flux1-dev-kontext_fp8_scaled.safetensors) | `models/diffusion_models` | 11.90 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/Comfy-Org/flux1-kontext-dev_ComfyUI) |
| [flux1-kontext-dev-Q4_K_S.gguf](https://huggingface.co/QuantStack/FLUX.1-Kontext-dev-GGUF/resolve/main/flux1-kontext-dev-Q4_K_S.gguf) | `models/unet` | 6.80 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/QuantStack/FLUX.1-Kontext-dev-GGUF) |
| [FLUX.1-Turbo-Alpha.safetensors](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha/resolve/main/diffusion_pytorch_model.safetensors) | `models/loras` | 0.69 GB | [FLUX.1 dev Non-Commercial](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha) |
| [clip_l.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors) | `models/text_encoders` | 0.25 GB | [Apache 2.0](https://huggingface.co/comfyanonymous/flux_text_encoders) |
| [t5xxl_fp8_e4m3fn_scaled.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn_scaled.safetensors) | `models/text_encoders` | 5.16 GB | [Apache 2.0](https://huggingface.co/comfyanonymous/flux_text_encoders) |
| [t5-v1_1-xxl-encoder-Q4_K_M.gguf](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf/resolve/main/t5-v1_1-xxl-encoder-Q4_K_M.gguf) | `models/text_encoders` | 2.90 GB | [Apache 2.0](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf) |
| [ae.safetensors](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors) | `models/vae` | 0.34 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged) |

## FLUX.2 Klein

| File | Put it in | Size | Licence |
|---|---|---|---|
| [flux-2-klein-4b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8/resolve/main/flux-2-klein-4b-fp8.safetensors) | `models/diffusion_models` | 4.07 GB | [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8) |
| [flux-2-klein-4b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF/resolve/main/flux-2-klein-4b-Q4_K_M.gguf) | `models/unet` | 2.60 GB | [Apache 2.0](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF) |
| [flux-2-klein-4b.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-4B/resolve/main/split_files/diffusion_models/flux-2-klein-4b.safetensors) | `models/diffusion_models` | 7.75 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux2-klein-4B) |
| [flux-2-klein-base-4b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8/resolve/main/flux-2-klein-base-4b-fp8.safetensors) | `models/diffusion_models` | 4.09 GB | [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8) |
| [flux-2-klein-base-4b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-base-4B-GGUF/resolve/main/flux-2-klein-base-4b-Q4_K_M.gguf) | `models/unet` | 2.42 GB | [Apache 2.0](https://huggingface.co/unsloth/FLUX.2-klein-base-4B-GGUF) |
| [flux-2-klein-base-4b.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-4B/resolve/main/split_files/diffusion_models/flux-2-klein-base-4b.safetensors) | `models/diffusion_models` | 7.75 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/flux2-klein-4B) |
| [flux-2-klein-base-9b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8/resolve/main/flux-2-klein-base-9b-fp8.safetensors) | `models/diffusion_models` | 9.57 GB | [FLUX Non-Commercial (login needed)](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8) |
| [flux-2-klein-base-9b-Q4_K_M.gguf](https://huggingface.co/unsloth/FLUX.2-klein-base-9B-GGUF/resolve/main/flux-2-klein-base-9b-Q4_K_M.gguf) | `models/unet` | 5.91 GB | [FLUX Non-Commercial](https://huggingface.co/unsloth/FLUX.2-klein-base-9B-GGUF) |
| [qwen_3_4b.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors) | `models/text_encoders` | 8.04 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/z_image_turbo) |
| [Qwen3-4B-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q4_K_M.gguf) | `models/text_encoders` | 2.50 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen3-4B-GGUF) |
| [qwen_3_8b_fp8mixed.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-9B/resolve/main/split_files/text_encoders/qwen_3_8b_fp8mixed.safetensors) | `models/text_encoders` | 8.66 GB | [FLUX Non-Commercial](https://huggingface.co/Comfy-Org/flux2-klein-9B) |
| [Qwen3-8B-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen3-8B-GGUF/resolve/main/Qwen3-8B-Q4_K_M.gguf) | `models/text_encoders` | 5.03 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen3-8B-GGUF) |
| [flux2-vae.safetensors](https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors) | `models/vae` | 0.34 GB | [see model page](https://huggingface.co/Comfy-Org/flux2-dev) |

## Qwen-Image-Edit 2509

| File | Put it in | Size | Licence |
|---|---|---|---|
| [qwen_image_edit_2509_fp8_e4m3fn.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/resolve/main/split_files/diffusion_models/qwen_image_edit_2509_fp8_e4m3fn.safetensors) | `models/diffusion_models` | 20.43 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI) |
| [Qwen-Image-Edit-2509-Q4_K_S.gguf](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF/resolve/main/Qwen-Image-Edit-2509-Q4_K_S.gguf) | `models/unet` | 12.20 GB | [Apache 2.0](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF) |
| [Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors](https://huggingface.co/lightx2v/Qwen-Image-Lightning/resolve/main/Qwen-Image-Edit-2509/Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors) | `models/loras` | 0.85 GB | [Apache 2.0](https://huggingface.co/lightx2v/Qwen-Image-Lightning) |
| [qwen_2.5_vl_7b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | `models/text_encoders` | 9.38 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |
| [Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf) | `models/text_encoders` | 4.68 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |
| [Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/mmproj-BF16.gguf) | `models/text_encoders` | 1.35 GB | [Apache 2.0](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |
| [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors) | `models/vae` | 0.25 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |

## Wan 2.1 video

| File | Put it in | Size | Licence |
|---|---|---|---|
| [wan2.1_t2v_1.3B_fp16.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/diffusion_models/wan2.1_t2v_1.3B_fp16.safetensors) | `models/diffusion_models` | 2.84 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [wan2.1_vace_1.3B_fp16.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/diffusion_models/wan2.1_vace_1.3B_fp16.safetensors) | `models/diffusion_models` | 4.31 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [umt5_xxl_fp8_e4m3fn_scaled.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | `models/text_encoders` | 6.74 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [umt5-xxl-encoder-Q4_K_M.gguf](https://huggingface.co/city96/umt5-xxl-encoder-gguf/resolve/main/umt5-xxl-encoder-Q4_K_M.gguf) | `models/text_encoders` | 3.66 GB | [Apache 2.0](https://huggingface.co/city96/umt5-xxl-encoder-gguf) |
| [wan_2.1_vae.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | `models/vae` | 0.25 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors](https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors) | `models/loras` | 0.09 GB | [see model page](https://huggingface.co/Kijai/WanVideo_comfy) |

## TripoSplat (image to 3D)

| File | Put it in | Size | Licence |
|---|---|---|---|
| [triposplat_fp16.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/diffusion_models/triposplat_fp16.safetensors) | `models/diffusion_models` | 0.74 GB | [MIT](https://huggingface.co/VAST-AI/TripoSplat) |
| [dino_v3_vit_h.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/clip_vision/dino_v3_vit_h.safetensors) | `models/clip_vision` | 1.68 GB | [see model page](https://huggingface.co/VAST-AI/TripoSplat) |
| [triposplat_vae_decoder_fp16.safetensors](https://huggingface.co/VAST-AI/TripoSplat/resolve/main/vae/triposplat_vae_decoder_fp16.safetensors) | `models/vae` | 0.58 GB | [MIT](https://huggingface.co/VAST-AI/TripoSplat) |
| [birefnet.safetensors](https://huggingface.co/Comfy-Org/BiRefNet/resolve/main/background_removal/birefnet.safetensors) | `models/background_removal` | 0.44 GB | [MIT](https://huggingface.co/Comfy-Org/BiRefNet) |
| [flux2-vae.safetensors](https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors) | `models/vae` | 0.34 GB | [see model page](https://huggingface.co/Comfy-Org/flux2-dev) |

**Only if you download by hand, check the file name:**
- `FLUX.1-Turbo-Alpha.safetensors` can arrive as `diffusion_pytorch_model.safetensors`. Then rename it to `FLUX.1-Turbo-Alpha.safetensors`.
- `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf` arrives as `mmproj-BF16.gguf`. Then rename it to `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf`.
