# Set up ComfyUI on Windows

These files are made for **NVIDIA** graphics cards on Windows 10 or 11. AMD and Intel cards are not covered.

## 1. Install

1. Download ComfyUI Desktop from [comfy.org/download](https://www.comfy.org/download).
2. Run the installer and open ComfyUI Desktop.
3. Check that **Hardware** shows your NVIDIA card. Keep the other settings.
4. Click **Install**.

## 2. Check your graphics memory

Open the Task Manager → *Performance* → *GPU*. Look at **Dedicated GPU memory**. Then check [which models fit](hardware-guide.md).

## 3. Know your folders

Your models and images are in `ComfyUI-Shared`. To open it, paste this into the address bar of the Explorer:

```
%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Shared
```

Not there? Then look for `ComfyUI-Shared` in your user folder.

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

**Little space on drive C:?** Models need a lot of room. In the settings of ComfyUI Desktop you can add a models folder on another drive. The download script offers it as well.

Older versions of ComfyUI Desktop use `Documents/ComfyUI` instead. The folders inside have the same names.

After adding a model, press **R** in ComfyUI to refresh the lists.

## 4. Get the models

Use the [download script](../download-models/). It finds this folder by itself.

## 5. Optional: GGUF for smaller cards

With less than 12 GB graphics memory, use the `_mac-gguf` workflows. They need the custom node **ComfyUI-GGUF** by city96.

1. Open a `_mac-gguf` workflow. ComfyUI tells you that nodes are missing.
2. Click **Install All**. Or click **Open Manager**, search for **ComfyUI-GGUF** and click **Install**.
3. Restart ComfyUI.
