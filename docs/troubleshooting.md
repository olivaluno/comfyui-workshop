# Something does not work

| What you see | What to do |
|---|---|
| **"Trying to convert Float8_e4m3fn to the MPS backend"** | You loaded an fp8 model on a Mac. Open the `_mac-gguf` version of the workflow. |
| **"_int_mm is not currently implemented for the MPS device"** | You loaded an int8 model on a Mac. Use the GGUF file. |
| **Red node "UnetLoaderGGUF" or "CLIPLoaderGGUF"** | Install the custom node ComfyUI-GGUF and restart. |
| **"Value not in list"** | The model file is missing, in the wrong folder or has another name. Compare it with the START HERE note, then press **R**. |
| **A model name contains `\`** | The workflow was saved on Windows with subfolders. Pick the file again from the list. |
| **"Out of memory", or the computer freezes** | Close other apps. Use a smaller GGUF file (Q3 or Q2). Lower the image size. |
| **The image is only noise or grey** | Check that model, text encoder and VAE belong together. FLUX.1 uses `ae`, FLUX.2 uses `flux2-vae`. |
| **The image looks burnt or oversaturated** | CFG is too high. With a speed LoRA or a distilled model, CFG must be 1. |
| **The negative prompt does nothing** | That is normal at CFG 1. |
| **The compare node is empty** | Switch on **Nodes 2.0** in the ComfyUI menu. |
| **"Can't find mmproj file"** | Lesson 12 on a Mac: the file must be called `Qwen2.5-VL-7B-Instruct-mmproj-BF16.gguf` and sit next to the text encoder. |
| **The download script finds no Python** | Install ComfyUI Desktop and open it once. The script uses the Python that comes with it. |
| **The download stopped** | Start the script again. It continues where it stopped. |
| **The download asks for a login** | FLUX.2 Klein 9B: sign in to Hugging Face and accept the licence. Civitai: sign in. |
| **The 3D model is not in the list** | Copy it to `ComfyUI-Shared/input/3d` and restart, or use the upload button. |

Still stuck? Send your teacher a screenshot of the error, the name of the workflow, your chip or graphics card, and your memory.
