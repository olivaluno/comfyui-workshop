# ComfyUI workshop files

Annotated ComfyUI workflows for the AI courses at the University of Applied Arts Vienna (die Angewandte) and the University of Arts Linz (Kunstuniversität Linz).

## Start here

1. **Install ComfyUI** for your computer: [Windows](docs/setup-windows.md) or [Mac](docs/setup-mac.md).
2. **Download this repository:** green *Code* button → *Download ZIP*, then unzip it.
3. **Get the models:** start the [download script](download-models/) and type `01`. It puts the files in the right place.
4. **Open lesson 01:** drag `text-to-image_sd15.json` onto the ComfyUI window.
5. **Follow the START HERE note** on the left side of the workflow.

## Which file is for me?

| File name ends with | Use it on |
|---|---|
| `_windows-nvidia` | Windows with an NVIDIA graphics card |
| `_mac-gguf` | Mac with an M1, M2, M3 or newer chip. Saves memory. |
| `_mac-native` | Mac with 32 GB memory or more. No extra node needed. Lesson 11 only. |
| neither | Windows and Mac |

Does your NVIDIA card have less than 12 GB memory? The `_mac-gguf` files also work on Windows and need less memory. You need the ComfyUI-GGUF custom node for them.

**Why two versions?** Many large models are published as **fp8** files. The Mac graphics chip cannot calculate with fp8, and that is the same on an M1 and an M3 Pro. Mac users take **GGUF** files instead, or the original uncompressed files if they have enough memory. What differs between Macs is memory and speed. More in [Which model runs on my computer?](docs/hardware-guide.md)

## Lessons

| | Lesson | Memory, rule of thumb |
|---|---|---|
| 01 | [Text to image with SD 1.5](workflows/01_text-to-image_sd15/) | any |
| 02 | [Resize an image](workflows/02_resize-image/) | any |
| 03 | [Add noise](workflows/03_add-noise/) | any |
| 04 | [Image to image with SD 1.5](workflows/04_image-to-image_sd15/) | any |
| 05 | [Latent walk](workflows/05_latent-walk/) | any |
| 06 | [Upscale with a model](workflows/06_upscale-image/) | any |
| 07 | [LoRAs, upscaling and refining](workflows/07_lora_style-and-upscale/) | any |
| 08 | [3D view to image](workflows/08_3d-to-image/) | any (SD 1.5) / see lesson 10 (Kontext) |
| 09 | [Text to image with FLUX.1 schnell](workflows/09_flux-schnell/) | 16 GB Mac / 12 GB VRAM |
| 10 | [Edit images with FLUX.1 Kontext](workflows/10_flux-kontext/) | 24 GB Mac / 12 GB VRAM |
| 11 | [FLUX.2 Klein](workflows/11_flux2-klein/) | 16 GB Mac / 8 GB VRAM |
| 12 | [Edit images with Qwen-Image-Edit 2509](workflows/12_qwen-image-edit/) | 32 GB Mac / 16 GB VRAM |
| 13 | [Video with Wan 2.1](workflows/13_wan-video/) | 24 GB Mac / 8 GB VRAM |
| 14 | [Train your own LoRA](workflows/14_train-lora/) | 16 GB Mac / 8 GB VRAM |
| 15 | [Showcase: from text to 3D to scene](workflows/15_showcase_text-to-3d-to-scene/) | see lessons 11 and 12 |

Lessons 01 to 07 are the best start on every computer.

## Help

- [Which model runs on my computer?](docs/hardware-guide.md)
- [Download script for the models](download-models/)
- [Other ways to download models](docs/downloading-models.md)
- [All models with links, sizes and licences](docs/models.md)
- [Something does not work](docs/troubleshooting.md)
- [Glossary](docs/glossary.md)

## Licences

Most example images were generated with AI for this course. The 3D model *Forest House* ([lesson 08](workflows/08_3d-to-image/)) is by peachyroyalty, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The dog and the hiking video ([lesson 13](workflows/13_wan-video/)) come from the official ComfyUI examples.

Every model has its own licence. FLUX.1 Kontext and FLUX.2 Klein 9B are for **non-commercial** use. Check the [model list](docs/models.md) before you use results in paid work.
