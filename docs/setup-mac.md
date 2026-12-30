# Set up ComfyUI on a Mac

You need a Mac with an **M1 chip or newer** and macOS 13 or later. Intel Macs are not supported.

## 1. Check your chip and memory

Apple menu → *About This Mac*. Write down **Chip** and **Memory**. Memory decides which models you can use. See [which models fit](hardware-guide.md).

## 2. Install

1. Download ComfyUI Desktop from [comfy.org/download](https://www.comfy.org/download).
2. Drag it to *Applications* and open it.
3. Check that **Hardware** shows your Apple chip. Keep the other settings and click **Install**.

## 3. Install the GGUF node

All `_mac-gguf` workflows need the custom node **ComfyUI-GGUF** by city96.

1. Open a `_mac-gguf` workflow. ComfyUI tells you that nodes are missing.
2. Click **Install All**. Or click **Open Manager**, search for **ComfyUI-GGUF** and click **Install**.
3. Restart ComfyUI.

## 4. Know your folders

Your models and images are in `ComfyUI-Shared` in your home folder.

```
ComfyUI-Shared/
├── input/            your images
├── output/           your results
└── models/
    ├── checkpoints/
    ├── diffusion_models/
    ├── unet/         GGUF models
    ├── text_encoders/
    ├── loras/
    ├── vae/
    └── upscale_models/
```

Older versions of ComfyUI Desktop use `Documents/ComfyUI` instead. The folders inside have the same names.

After adding a model, press **R** in ComfyUI to refresh the lists.

## 5. Get the models

Use the [download script](../download-models/). It finds this folder by itself.

## Good to know

- **Do not download fp8 image models.** They stop with an error on every Mac.
- Close your browser and other large apps before you run FLUX, Qwen or Wan.
- The first run is slower, because the model has to load.
