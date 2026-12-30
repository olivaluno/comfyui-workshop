#!/usr/bin/env python3
"""Downloads the models for the workshop lessons into your ComfyUI models folder.

Start it with download-models_windows.bat or download-models_mac.command.
Needs only Python 3.9+ and curl (part of Windows 10/11 and macOS).

Without questions:  python download_models.py --lessons 01 11 --models-dir /path/to/ComfyUI/models
"""
import argparse, hashlib, json, os, platform, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "models.json").read_text(encoding="utf-8"))
FILES, LESSONS = DATA["files"], DATA["lessons"]
HOME = Path.home()


def gb(n):
    return f"{n / 1e9:.1f} GB" if n >= 1e8 else f"{n / 1e6:.0f} MB"


def find_models_dirs():
    """Every ComfyUI models folder on this computer, the most likely one first."""
    found = []
    if platform.system() == "Windows":
        config = Path(os.environ.get("APPDATA", HOME / "AppData/Roaming"))
    else:
        config = HOME / "Library/Application Support"
    try:  # current ComfyUI Desktop
        found += json.loads((config / "Comfy Desktop/settings.json").read_text(encoding="utf-8")).get("modelsDirs") or []
    except (OSError, ValueError):
        pass
    if platform.system() == "Windows":
        local = Path(os.environ.get("LOCALAPPDATA", HOME / "AppData/Local"))
        found.append(local / "Comfy-Desktop/ComfyUI-Shared/models")
    found.append(HOME / "ComfyUI-Shared/models")
    try:  # older ComfyUI Desktop
        base = json.loads((config / "ComfyUI/config.json").read_text(encoding="utf-8")).get("basePath")
        if base:
            found.append(Path(base) / "models")
    except (OSError, ValueError):
        pass
    found += [HOME / "Documents/ComfyUI/models", HOME / "ComfyUI/models"]
    unique = []
    for p in map(Path, found):
        if p.is_dir() and p not in unique:
            unique.append(p)
    return unique


def ask_models_dir():
    found = find_models_dirs()
    if found:
        print("ComfyUI models folder found:")
        for i, p in enumerate(found, 1):
            print(f"  {i}  {p}")
        answer = input("Press Enter to use 1, type another number, or paste a different folder: ").strip()
        if not answer:
            return found[0]
        if answer.isdigit() and 1 <= int(answer) <= len(found):
            return found[int(answer) - 1]
    else:
        print("No ComfyUI models folder found. Is ComfyUI installed, and did you open it once?")
        answer = input("Drag your ComfyUI 'models' folder in here and press Enter: ").strip()
    answer = answer.strip("\"'")
    if platform.system() != "Windows":
        answer = re.sub(r"\\(.)", r"\1", answer)  # Terminal writes "My\ Folder" when you drag a folder in
    path = Path(answer).expanduser()
    if not answer or not path.is_dir():
        sys.exit(f"This folder does not exist: {answer}")
    return path


def ask_computer():
    if platform.system() == "Windows":
        print("\nHow much graphics memory (VRAM) does your NVIDIA card have?")
        print("  1  12 GB or more, or I only want lessons 01-07 or 11")
        print("  2  less than 12 GB: smaller GGUF files, use the _mac-gguf workflows")
        return "mac-gguf" if input("Number [1]: ").strip() == "2" else "windows"
    return "mac-gguf"


def names_for(lesson, computer):
    if computer == "mac-native" and "mac-native" not in lesson:
        computer = "mac-gguf"
    return lesson["any"] + lesson.get(computer, [])


def is_complete(path, info):
    # Publishers sometimes update a file without renaming it. A file with the same
    # name and almost the same size is another version that works, so keep it.
    return path.is_file() and abs(path.stat().st_size - info["bytes"]) < info["bytes"] * 0.02


def missing(names, models):
    return [n for n in names if not is_complete(models / FILES[n]["folder"] / n, FILES[n])]


def ask_lessons(computer, models):
    print("\nLessons (02 and 03 need no models):")
    for l in LESSONS:
        names = names_for(l, computer)
        todo = sum(FILES[n]["bytes"] for n in missing(names, models))
        print(f"  {l['id']:<4}{l['title']:<36}{gb(todo) + ' to download' if todo else 'complete'}")
    print("Lessons share files. Shared files are downloaded only once.")
    return input("Which lessons? For example: 01 04 11   (or: all) ").replace(",", " ").split()


def pick(wanted):
    if [w.lower() for w in wanted] == ["all"]:
        return LESSONS
    by_id = {l["id"]: l for l in LESSONS}
    chosen = []
    for w in wanted:
        w = w.lower()
        key = w if w in by_id else w.zfill(2)
        if key in by_id:
            chosen.append(by_id[key])
        elif key in ("02", "03"):
            print(f"Lesson {key} needs no models.")
        else:
            sys.exit(f"There is no lesson '{w}'.")
    return chosen


def checksum(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 22):
            h.update(block)
    return h.hexdigest()


def download(name, models):
    """Returns None if everything is fine, otherwise a sentence about the problem."""
    info = FILES[name]
    target = models / info["folder"] / name
    if "login" in info:
        return f"{name}: needs a login. Accept the licence on {info['login']} and download it there into {target.parent}"
    if target.exists() and target.stat().st_size > 0:
        return f"{name}: an incomplete file with this name is already there. Delete it and start again: {target}"
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(name + ".part")
    if part.exists() and part.stat().st_size > info["bytes"]:
        part.unlink()
    if not part.exists() or part.stat().st_size < info["bytes"]:
        result = subprocess.run(["curl", "--location", "--fail", "--retry", "5", "--retry-delay", "3",
                                 "--continue-at", "-", "--progress-bar", "--output", str(part), info["url"]])
        if result.returncode:
            return f"{name}: the download stopped (curl error {result.returncode}). Start again, it continues where it stopped."
    print("Checking the file ...")
    if part.stat().st_size != info["bytes"] or checksum(part) != info["sha256"]:
        part.unlink()
        return f"{name}: the file arrived damaged and was removed. Start again."
    os.replace(part, target)


def main():
    ap = argparse.ArgumentParser(description="Download the models for the workshop lessons.")
    ap.add_argument("--lessons", nargs="+", metavar="ID", help="for example 01 04 11, or all")
    ap.add_argument("--computer", choices=["windows", "mac-gguf", "mac-native"], help="which workflow files you use")
    ap.add_argument("--models-dir", type=Path, help="your ComfyUI models folder")
    ap.add_argument("--dry-run", action="store_true", help="only show what is missing")
    a = ap.parse_args()

    if not shutil.which("curl"):
        sys.exit("The program 'curl' is missing. It is part of Windows 10 and 11 and of macOS.")
    print("Workshop model download\n")
    models = a.models_dir or ask_models_dir()
    if not models.is_dir():
        sys.exit(f"This folder does not exist: {models}")
    computer = a.computer or (("windows" if platform.system() == "Windows" else "mac-gguf") if a.lessons else ask_computer())
    chosen = pick(a.lessons or ask_lessons(computer, models))
    if not chosen:
        return
    if not a.computer and not a.lessons and computer == "mac-gguf" and platform.system() == "Darwin" and any("mac-native" in l for l in chosen):
        print("\nLesson 11 on a Mac: which version?")
        print("  1  GGUF: small, for every Mac. Needs the ComfyUI-GGUF node.")
        print("  2  native: original quality, 32 GB memory or more. No extra node.")
        if input("Number [1]: ").strip() == "2":
            computer = "mac-native"

    names = list(dict.fromkeys(n for l in chosen for n in names_for(l, computer)))
    todo = missing(names, models)
    total = sum(FILES[n]["bytes"] for n in todo)
    print(f"\n{len(names) - len(todo)} of {len(names)} files are already there.")
    if not todo:
        print("Nothing to download.")
        return
    for n in todo:
        print(f"  {n}  ->  {FILES[n]['folder']}  ({gb(FILES[n]['bytes'])})")
    free = shutil.disk_usage(models).free
    print(f"To download: {gb(total)}. Free on this drive: {gb(free)}.")
    if a.dry_run:
        return
    if total + 2e9 > free:
        sys.exit("Not enough free space. Choose fewer lessons or free some space.")
    if not a.lessons and input("Start? [Y/n] ").strip().lower() in ("n", "no"):
        return

    problems = []
    for i, n in enumerate(todo, 1):
        print(f"\n[{i}/{len(todo)}] {n}", flush=True)
        problem = download(n, models)
        if problem:
            print(problem)
            problems.append(problem)
    print(f"\nFinished: {len(todo) - len(problems)} of {len(todo)} files downloaded.")
    if problems:
        print("\nStill open:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("Press R in ComfyUI to refresh the model lists.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped. Start again to continue where it stopped.")
    except EOFError:
        sys.exit("\nNo answer. Stopped.")
