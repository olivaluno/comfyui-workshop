# 13 · Video with Wan 2.1

Three workflows: **a** text to video, **b** image to video, **c** replace something in a video.

## Files

| Workflow | Computer |
|---|---|
| [a_text-to-video_windows-nvidia.json](a_text-to-video_windows-nvidia.json) | Windows (NVIDIA) |
| [b_image-to-video_windows-nvidia.json](b_image-to-video_windows-nvidia.json) | Windows (NVIDIA) |
| [c_video-edit_windows-nvidia.json](c_video-edit_windows-nvidia.json) | Windows (NVIDIA) |
| [a_text-to-video_mac-gguf.json](a_text-to-video_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [b_image-to-video_mac-gguf.json](b_image-to-video_mac-gguf.json) | Mac, GGUF (M1 or newer) |
| [c_video-edit_mac-gguf.json](c_video-edit_mac-gguf.json) | Mac, GGUF (M1 or newer) |

Drag a `.json` file onto the ComfyUI window to open it. The **START HERE** note on the left tells you what to do.

## Input files

- [input/dog.jpg](input/dog.jpg)
- [input/fox.png](input/fox.png)
- [input/hiking.mp4](input/hiking.mp4)
- [input/hiking_masked.png](input/hiking_masked.png)

The hiking video, its masked frame and the dog come from the official ComfyUI example workflows.

## Models

**Easiest way:** start the [download script](../../download-models/) and enter **13**. It gets every file, gives it the right name and puts it in the right folder.

By hand: use the links below. ComfyUI can also download the `.safetensors` files itself ([all three ways](../../docs/downloading-models.md)).

**Windows and Mac**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [wan2.1_t2v_1.3B_fp16.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/diffusion_models/wan2.1_t2v_1.3B_fp16.safetensors) | `models/diffusion_models` | 2.84 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [wan_2.1_vae.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | `models/vae` | 0.25 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |
| [Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors](https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors) | `models/loras` | 0.09 GB | [see model page](https://huggingface.co/Kijai/WanVideo_comfy) |
| [wan2.1_vace_1.3B_fp16.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/diffusion_models/wan2.1_vace_1.3B_fp16.safetensors) | `models/diffusion_models` | 4.31 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |

**Windows (NVIDIA)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [umt5_xxl_fp8_e4m3fn_scaled.safetensors](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | `models/text_encoders` | 6.74 GB | [Apache 2.0](https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged) |

**Mac, GGUF (M1 or newer)**

| File | Put it in | Size | Licence |
|---|---|---|---|
| [umt5-xxl-encoder-Q4_K_M.gguf](https://huggingface.co/city96/umt5-xxl-encoder-gguf/resolve/main/umt5-xxl-encoder-Q4_K_M.gguf) | `models/text_encoders` | 3.66 GB | [Apache 2.0](https://huggingface.co/city96/umt5-xxl-encoder-gguf) |

For the `mac-gguf` files, first install **ComfyUI-GGUF** ([how to](../../docs/setup-mac.md)).

## Try this

- Change only the camera movement in the prompt.
- Use your own still image in file b.

[Back to the overview](../../README.md)
