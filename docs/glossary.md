# Glossary

| Word | Meaning |
|---|---|
| **Checkpoint** | One file with the image model, the text encoder and the VAE. |
| **Diffusion model** | The part that makes the image. FLUX, Qwen and Wan come as separate files. |
| **Text encoder / CLIP** | Turns your prompt into numbers the model understands. |
| **VAE** | Translates between pixels and latents. |
| **Latent** | The compressed form of an image. The model works in it. |
| **Sampler** | The method that removes the noise step by step. |
| **Steps** | How many denoising passes. |
| **CFG** | How strictly the model follows your prompt. |
| **Denoise** | How much of the input image is replaced. 0 is nothing, 1 is everything. |
| **Seed** | The number that sets the starting noise. |
| **LoRA** | A small add-on that gives a model a style, a subject or more speed. |
| **Distilled model** | A model trained to need only a few steps. |
| **fp16, fp8** | How precisely numbers are stored. fp8 needs half the memory of fp16. It does not run on the Mac GPU. |
| **GGUF** | A compressed model format. It runs on Mac and Windows. |
| **Q2, Q4, Q8** | GGUF sizes. A higher number means better quality and a larger file. |
| **VRAM** | The memory of a graphics card. |
| **Unified memory** | On a Mac, processor and graphics share one memory. |
| **MPS** | Apple's system for calculations on the Mac GPU. |
| **CUDA** | The same for NVIDIA cards. |
| **Bypass** | Skip a node. Select it and press Ctrl+B, or Cmd+B on a Mac. |
