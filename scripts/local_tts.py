#!/usr/bin/env python3
"""local-tts-skills CLI: compare 11 local TTS skills, pick one for your needs, and install it.

Subcommands:
  list                     comparison table (references/models.json)
  pick [filters]           ranked matches with a reason, repo URL and install commands
  install <repo>... [--codex] [--project] [--yes]
                           print the git clone plan; --yes runs it
  doctor                   OS, architecture, GPU and installed skills

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "references" / "models.json"

LANG_ALIASES = {
    "chinese": "zh", "mandarin": "zh", "cmn": "zh", "zh-cn": "zh", "zh-hans": "zh", "zh-hant": "zh",
    "zh-tw": "zh-tw", "taiwanese mandarin": "zh-tw",
    "cantonese": "yue", "zh-hk": "yue", "english": "en", "japanese": "ja", "korean": "ko",
    "french": "fr", "german": "de", "spanish": "es", "portuguese": "pt", "pt-br": "pt",
    "italian": "it", "russian": "ru", "turkish": "tr", "arabic": "ar", "vietnamese": "vi",
    "indonesian": "id", "hindi": "hi", "taiwanese": "nan", "hokkien": "nan", "taiwanese hokkien": "nan",
}
COMMERCIAL = {"yes": "yes", "conditions": "with conditions", "no": "no"}
MACOS = {"metal": "yes (Metal)", "metal-slow": "yes (Metal, slow)", "cpu": "yes (CPU)",
         "mps": "yes", "apple-silicon": "Apple Silicon", None: "no"}


def load() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def repo_url(owner: str, repo: str) -> str:
    return f"https://github.com/{owner}/{repo}"


def norm_lang(code: str) -> str:
    c = code.strip().lower().replace("_", "-")
    if c in LANG_ALIASES:
        return LANG_ALIASES[c]
    if c.startswith("zh-") or c.startswith("yue"):
        return "yue" if c.startswith("yue") else "zh"
    return c.split("-")[0]


def speaks(m: dict, lang: str) -> bool:
    langs = m["languages"]
    if "*" in langs:
        return True
    if lang == "zh-tw":
        return "zh" in langs
    return lang in langs


def yn(v: bool) -> str:
    return "yes" if v else "-"


def table(rows: list[list[str]], head: list[str]) -> str:
    w = [max(len(str(r[i])) for r in rows + [head]) for i in range(len(head))]
    line = lambda r: "  ".join(str(c).ljust(w[i]) for i, c in enumerate(r)).rstrip()
    return "\n".join([line(head), line(["-" * x for x in w])] + [line(r) for r in rows])


# ---------------------------------------------------------------- list

def cmd_list(a) -> None:
    d = load()
    if a.json:
        print(json.dumps(d["models"], indent=2, ensure_ascii=False))
        return
    rows = [[m["repo"], m["model"], m["languages_label"],
             m["builtin_note"] or "-", yn(m["clone"]), yn(m["design"]),
             COMMERCIAL[m["commercial"]], MACOS[m["macos"]]] for m in d["models"]]
    print(table(rows, ["Repo", "Model", "Languages", "Built-in voices", "Clone", "Design", "Commercial", "macOS"]))
    print("\nControls and limits:")
    for m in d["models"]:
        extra = f"{m['controls']}. " if m["controls"] else ""
        print(f"  {m['repo']}: {extra}{m['limits']}")
    print(f"\nVoice cloning comparison: {d['comparison_articles']['voice_cloning']}")
    print(f"Built-in voice comparison: {d['comparison_articles']['builtin_voices']}")


# ---------------------------------------------------------------- pick

def score(m: dict, a, lang: str | None) -> tuple[float, list[str]] | None:
    """Return (score, reasons) or None when the model does not fit."""
    why: list[str] = []
    s = 0.0
    if lang:
        if not speaks(m, lang):
            return None
        if "*" in m["languages"]:
            why.append(f"{m['language_count']} languages")
        elif lang == "zh-tw" and m["repo"] == "bluemagpie-tts":
            s += 3
            why.append("Taiwanese Mandarin")
        else:
            why.append(f"speaks {lang}")
    if a.clone:
        if not m["clone"]:
            return None
        why.append("clones a voice")
    if a.design:
        if not m["design"]:
            return None
        why.append("designs a voice from a description")
    if a.builtin:
        if not m["builtin_voices"]:
            return None
        why.append(f"built-in: {m['builtin_note']}")
    if a.commercial:
        if m["commercial"] == "no":
            return None
        if m["commercial"] == "yes":
            s += 2
            why.append(f"{m['license']}, commercial use")
        else:
            why.append(f"commercial use with conditions ({m['license']})")
    elif m["commercial"] == "no":
        why.append("non-commercial only")
    apple = a.gpu == "apple"
    if a.os == "macos" or apple:
        if "macos" not in m["os"]:
            return None
        if m["macos"] == "apple-silicon" and a.gpu not in (None, "apple"):
            return None
        if m["macos"] == "metal-slow":
            s -= 2
            why.append("slow on Metal")
        elif m["macos"] == "cpu":
            why.append("CPU on macOS")
        else:
            s += 2
            why.append("GPU on Mac")
    elif a.os == "linux":
        if "linux" not in m["os"]:
            return None
    if a.gpu and not apple and a.os != "macos":
        if a.gpu == "none":
            if m["cpu_friendly"]:
                s += 2
                why.append("runs well on a CPU")
            else:
                why.append("CPU fallback")
            if m["repo"] == "fish-drama3-tts":
                s -= 2
        elif a.gpu in m["gpu"]:
            s += 2
            why.append(f"{a.gpu.upper() if a.gpu == 'amd' else a.gpu.capitalize()} GPU support")
        else:
            why.append("runs on CPU here")
    # Breadth of features breaks ties.
    s += sum([m["builtin_voices"], m["clone"], m["design"], bool(m["controls"])]) * 0.5
    s += {"yes": 1, "conditions": 0.5, "no": 0}[m["commercial"]]
    s += 0.5 if m["language_count"] >= 10 else 0
    return s, why


def features(m: dict) -> str:
    f = [f"built-in ({m['builtin_note']})" if m["builtin_voices"] else "", "clone" if m["clone"] else "",
         "design" if m["design"] else "", f"{m['languages_label']} languages" if m["language_count"] > 2 else
         m["languages_label"], f"commercial: {COMMERCIAL[m['commercial']]}"]
    return ", ".join(x for x in f if x)


def cmd_pick(a) -> None:
    d = load()
    lang = norm_lang(a.lang) if a.lang else None
    found = []
    for i, m in enumerate(d["models"]):
        r = score(m, a, lang)
        if r:
            found.append((r[0], -i, m, r[1]))
    found.sort(key=lambda t: (t[0], t[1]), reverse=True)
    if a.json:
        print(json.dumps([{"repo": m["repo"], "model": m["model"], "score": round(s, 2), "reasons": why,
                           "url": repo_url(d["owner"], m["repo"]), "best_for": m["best_for"],
                           "limits": m["limits"], "article": m["article"]}
                          for s, _, m, why in found], indent=2, ensure_ascii=False))
        return
    if not found:
        print("No model matches every filter. Drop one filter, e.g. --design or --commercial, and run pick again.")
        sys.exit(1)
    shown = found[: a.top] if a.top else found
    for n, (s, _, m, why) in enumerate(shown, 1):
        mark = "  <- recommended" if n <= 2 else ""
        print(f"{n}. {m['repo']} ({m['model']}){mark}")
        print(f"   why: {', '.join(why) or features(m)}")
        print(f"   best for: {m['best_for']}")
        print(f"   note: {m['limits']} License: {m['license']}. {m['commercial_note']}")
        print(f"   repo: {repo_url(d['owner'], m['repo'])}")
        if m["article"]:
            print(f"   test: {m['article']}")
        print(f"   install: python3 {Path(__file__).name} install {m['repo']}   (add --codex for Codex)")
    rest = len(found) - len(shown)
    if rest > 0:
        print(f"\n{rest} more match. Run with --top 0 to list all.")


# ---------------------------------------------------------------- install

def skill_dir(codex: bool, project: bool) -> Path:
    base = Path.cwd() if project else Path.home()
    return base / (".agents" if codex else ".claude") / "skills"


def resolve_repo(d: dict, name: str) -> dict:
    key = re.sub(r"[^a-z0-9]", "", name.lower())
    for m in d["models"]:
        names = {m["repo"], m["repo"].removesuffix("-tts"), m["model"]}
        if key in {re.sub(r"[^a-z0-9]", "", n.lower()) for n in names}:
            return m
    raise SystemExit(f"Unknown repo '{name}'. Choose one of: {', '.join(m['repo'] for m in d['models'])}")


def cmd_install(a) -> None:
    d = load()
    models = [resolve_repo(d, n) for n in a.repo]
    dest_dir = skill_dir(a.codex, a.project)
    agent = "Codex" if a.codex else "Claude Code"
    plan = []
    for m in models:
        dest = dest_dir / m["repo"]
        if (dest / "SKILL.md").exists():
            print(f"{m['repo']}: already installed at {dest}")
            continue
        if dest.exists():
            raise SystemExit(f"{dest} exists but has no SKILL.md. Move it aside, then run install again.")
        plan.append((m, dest))
    if not plan:
        return
    print(f"Plan ({agent}, {'project' if a.project else 'user'} install):")
    for m, dest in plan:
        print(f"  git clone {repo_url(d['owner'], m['repo'])} {dest}")
    print("Each skill downloads its model only when you run its own setup, after a separate approval.")
    if not a.yes or a.dry_run:
        print("Run again with --yes to clone.")
        return
    if not shutil.which("git"):
        raise SystemExit("git is required. Install git, then run install again.")
    sys.stdout.flush()
    dest_dir.mkdir(parents=True, exist_ok=True)
    for m, dest in plan:
        r = subprocess.run(["git", "clone", "--depth", "1", repo_url(d["owner"], m["repo"]), str(dest)])
        if r.returncode:
            raise SystemExit(f"git clone failed for {m['repo']}.")
        print(f"Installed {m['repo']} at {dest}")
    first = plan[0][0]["repo"]
    call = f"${first}" if a.codex else f"/{first}"
    print(f"Restart {agent} if the skill is missing, then run `{call} doctor`.")


# ---------------------------------------------------------------- doctor

def detect_gpus() -> list[str]:
    system = platform.system()
    found: list[str] = []
    if system == "Darwin":
        return ["apple"] if platform.machine() == "arm64" else []
    if system == "Linux":
        text = ""
        if shutil.which("lspci"):
            try:
                out = subprocess.run(["lspci"], capture_output=True, text=True, timeout=10).stdout
                text = "\n".join(l for l in out.splitlines() if re.search(r"VGA|3D|Display", l))
            except (OSError, subprocess.SubprocessError):
                text = ""
        if not text:
            for vendor in Path("/sys/class/drm").glob("card*/device/vendor"):
                try:
                    text += vendor.read_text() + "\n"
                except OSError:
                    pass
        low = text.lower()
        if "nvidia" in low or "0x10de" in low:
            found.append("nvidia")
        if "intel" in low or "0x8086" in low:
            found.append("intel")
        if re.search(r"\bamd\b|ati |radeon|0x1002", low):
            found.append("amd")
        if "nvidia" not in found and shutil.which("nvidia-smi"):
            try:
                r = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True, timeout=10)
                if r.returncode == 0 and "GPU" in r.stdout:
                    found.append("nvidia")
            except (OSError, subprocess.SubprocessError):
                pass
    return found


def installed(d: dict) -> dict[str, list[str]]:
    places = {
        "Claude Code (user)": Path.home() / ".claude" / "skills",
        "Codex (user)": Path.home() / ".agents" / "skills",
        "Claude Code (project)": Path.cwd() / ".claude" / "skills",
        "Codex (project)": Path.cwd() / ".agents" / "skills",
    }
    res: dict[str, list[str]] = {}
    for m in d["models"]:
        res[m["repo"]] = [label for label, p in places.items() if (p / m["repo"] / "SKILL.md").exists()]
    return res


def cmd_doctor(a) -> None:
    d = load()
    system = platform.system()
    os_name = {"Darwin": "macos", "Linux": "linux"}.get(system, system.lower())
    wsl = system == "Linux" and "microsoft" in platform.release().lower()
    gpus = detect_gpus()
    inst = installed(d)
    if a.json:
        print(json.dumps({"os": os_name, "wsl": wsl, "arch": platform.machine(), "gpus": gpus,
                          "git": bool(shutil.which("git")), "installed": inst}, indent=2))
        return
    print(f"OS: {os_name}{' (WSL2)' if wsl else ''}, {platform.machine()}, Python {platform.python_version()}")
    print(f"GPU: {', '.join(gpus) if gpus else 'none detected (CPU)'}")
    print(f"git: {'found' if shutil.which('git') else 'missing'}")
    if os_name not in ("linux", "macos"):
        print("Run the skills on Linux, WSL2 (Ubuntu) or macOS.")
    print("\nSkills:")
    for repo, where in inst.items():
        print(f"  {repo:16} {', '.join(where) if where else '-'}")
    gpu = next((g for g in ("nvidia", "apple", "amd", "intel") if g in gpus), "none")
    flags = f"--os {os_name if os_name in ('linux', 'macos') else 'linux'} --gpu {gpu}"
    print(f"\nNext: python3 {Path(__file__).name} pick {flags} [--lang xx] [--clone] [--design] [--commercial]")


# ---------------------------------------------------------------- main

def main() -> None:
    p = argparse.ArgumentParser(prog="local_tts.py", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("list", help="comparison table")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("pick", help="rank models for your needs")
    s.add_argument("--lang", help="language code or name, e.g. ja, zh-tw, yue, vi, Taiwanese")
    s.add_argument("--clone", action="store_true", help="must clone a voice from a recording")
    s.add_argument("--design", action="store_true", help="must design a voice from a description")
    s.add_argument("--builtin", action="store_true", help="must have a built-in voice")
    s.add_argument("--commercial", action="store_true", help="must allow commercial use")
    s.add_argument("--os", choices=["linux", "macos"])
    s.add_argument("--gpu", choices=["intel", "amd", "nvidia", "apple", "none"])
    s.add_argument("--top", type=int, default=3, help="matches to show (0 = all, default 3)")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_pick)

    s = sub.add_parser("install", help="clone a skill (plan first, --yes to run)")
    s.add_argument("repo", nargs="+", help="repo or model name, e.g. voxcpm2-tts or kokoro")
    s.add_argument("--codex", action="store_true", help="install for Codex (.agents/skills)")
    s.add_argument("--project", action="store_true", help="install into the current project")
    s.add_argument("--yes", action="store_true", help="run the plan")
    s.add_argument("--dry-run", action="store_true", help="print the plan only")
    s.set_defaults(fn=cmd_install)

    s = sub.add_parser("doctor", help="system and installed skills")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_doctor)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
