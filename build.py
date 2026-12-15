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
    parser.add_argument("--river", action="store_true", help="渲染九镜航线《珠江两岸》")
    parser.add_argument("--compare", type=Path, metavar="VIDEO", help="使用本地参考视频合成七组对照")
    args = parser.parse_args()
    if args.compare and not args.compare.is_file():
        parser.error("找不到参考视频，请指定本地文件")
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
    env.pop("GZ_FILM", None)
    if args.blender or args.film or args.river or args.compare:
        run("score")
    if args.blender:
        run("environment")
        run("animation")
    if args.film:
        env.update(W="3840", AA="4")
        run("film", "film")
        run("deliver")
    if args.river:
        env.update(W="3840", AA="4", GZ_FILM="river")
        run("film", "film")
        run("delivery")
    if args.compare:
        env.update(GZ_FILM="river", GZ_REFERENCE=str(args.compare.resolve()))
        run("clips")
        run("pair", "render")
        run("duo")


if __name__ == "__main__":
    main()
