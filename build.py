"""Run from the checkout. Only the offline tour is built by default."""
import argparse
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="珠江新城 · 构建离线漫游")
    parser.add_argument("--blender", action="store_true", help="另存可编辑的场景和航拍相机")
    parser.add_argument("--film", action="store_true", help="使用 NVIDIA 显卡制作一分钟航拍短片")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    env = dict(os.environ, PYTHONUTF8="1", GZ_BUILD=str(root / "build"))
    env.setdefault("BLENDER_USER_RESOURCES", str(root / "build" / "blender-cache"))

    def run(module, *args):
        print(f"• {module}", flush=True)
        subprocess.run([sys.executable, "-u", module + ".py", *args],
                       cwd=root / "src", env=env, check=True)

    for name in ("main", "pack", "height", "clouds", "assemble"):
        run(name)
    print(root / "index.html", flush=True)
    if args.blender or args.film:
        run("score")
    if args.blender:
        run("environment")
        run("animation")
    if args.film:
        env.update(W="3840", AA="4")
        run("film", "film")
        run("deliver")


if __name__ == "__main__":
    main()
