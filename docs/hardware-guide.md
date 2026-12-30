# Which model runs on my computer?

Find your **memory** first. On Windows it is the graphics memory (VRAM), on a Mac the total memory.

| Model | Windows files | VRAM | Mac files | Mac memory | Tested on a Mac |
|---|---|---|---|---|---|
| [Stable Diffusion 1.5](../workflows/01_text-to-image_sd15/) | 2.1 GB | 4 GB | 2.1 GB | 8 GB | yes |
| [FLUX.2 Klein 4B](../workflows/11_flux2-klein/) | 12.4 GB | 8 GB | 5.4 GB | 16 GB, or 8 GB with Q2_K | yes |
| [FLUX.2 Klein 9B base](../workflows/11_flux2-klein/) | 18.6 GB | 16 GB | 11.3 GB | 24 GB | no |
| [FLUX.1 schnell](../workflows/09_flux-schnell/) | 17.2 GB | 12 GB | 10.3 GB | 16 GB | yes |
| [FLUX.1 Kontext](../workflows/10_flux-kontext/) | 18.3 GB | 12 GB | 11.0 GB | 24 GB, or 16 GB with Q3/Q2 | yes |
| [Qwen-Image-Edit 2509](../workflows/12_qwen-image-edit/) | 30.9 GB | 16 GB + 32 GB RAM | 19.3 GB | 32 GB | no |
| [Wan 2.1 1.3B video](../workflows/13_wan-video/) | 9.9 GB | 8 GB | 6.8 GB | 24 GB | no |

The file sizes are exact. The memory values are **rules of thumb**. "Tested" means: run on an M1 Max with 64 GB, macOS 26.2 and ComfyUI 0.46.3. Not every file of a lesson was run: SD 1.5 was tested with the CyberRealistic checkpoint and without the LoRAs, Klein 4B with files a and c (Q4_K_M), files a to d (Q2_K) and files a and b (native).

**Not tested:** Windows, and Macs with M2, M3 or newer chips. All workflows open in ComfyUI without missing nodes (with ComfyUI-GGUF installed), and all download links were checked.

## Where should I start?

| Your computer | Start with |
|---|---|
| Mac with 8 GB | Lessons 01-07, then Klein 4B with the Q2_K file |
| Mac with 16-18 GB | Lessons 01-07, Klein 4B, FLUX.1 schnell |
| Mac with 24-36 GB | All of the above, Kontext, Wan |
| Mac with 32 GB or more | Everything |
| Windows, 6-8 GB VRAM | Lessons 01-07, Klein 4B |
| Windows, 12 GB VRAM | All of the above, FLUX.1 schnell, Kontext, Wan |
| Windows, 16 GB VRAM or more | Everything |

## M1, M2, M3: does the chip matter?

**For speed, yes. For compatibility, no.** An M3 Pro is faster than an M1, but both run the same files and both fail with fp8. What decides is the memory: an M1 Max with 64 GB can load models that do not fit on an M3 with 16 GB.

Measured on the M1 Max:

| Task | Time |
|---|---|
| SD 1.5, 512 × 512, 8 steps | 5-9 seconds |
| FLUX.2 Klein 4B (Q2_K), 1024 × 1024, 4 steps | about 50 seconds |
| Editing one image with Klein 4B (Q2_K) | about 95 seconds |
| Combining two images with Klein 4B (Q2_K) | about 150 seconds |
| FLUX.2 Klein 4B (Q4_K_M), 1024 × 1024, 4 steps, first run | about 65 seconds |
| Combining two images with Klein 4B (Q4_K_M) | about 200 seconds |
| FLUX.2 Klein 4B (native), 1024 × 1024, 4 steps, first run | about 60 seconds |
| Editing one image with Klein 4B (native) | about 115 seconds |
| FLUX.1 schnell (Q4_K_S), 1024 × 1024, 4 steps, first run | about 2 minutes |
| FLUX.1 Kontext (Q4_K_S), two images, 8 steps | about 8 minutes |

## Why does fp8 not work on a Mac?

fp8 stores each number in 8 bits to save memory. Apple's graphics system (MPS) has no support for this number type, so ComfyUI stops with *"Trying to convert Float8_e4m3fn to the MPS backend"*. This also affects files named `fp8_scaled`. Files with `int8` in the name fail for a similar reason.

One exception: a **text encoder** in fp8 can run on a Mac, because ComfyUI calculates it on the processor and not on the graphics chip. The `_mac-gguf` workflows use GGUF there too, to save memory.

## Mac: GGUF or native?

FLUX.2 Klein 4B comes in both versions for the Mac.

| | `mac-gguf` | `mac-native` |
|---|---|---|
| Files to load | 5.4 GB | 16.1 GB |
| Memory, rule of thumb | 16 GB | 32 GB |
| Extra node | ComfyUI-GGUF | none |
| Automatic download | no, use the links | yes |
| Quality | slightly lower | original |

For FLUX.1 Kontext, Qwen and the 9B model, the original files are 18 to 41 GB. GGUF is the practical choice there.

## Which GGUF size?

| Ending | Use it when |
|---|---|
| `Q2_K` | memory is very tight, quality is visibly lower |
| `Q3_K_S` | 16 GB is just not enough for Q4 |
| `Q4_K_S`, `Q4_K_M` | normal choice |
| `Q6_K`, `Q8_0` | you have plenty of memory and want the best quality |

To switch, download another file from the same model page and pick it in the **Unet Loader (GGUF)** node.
