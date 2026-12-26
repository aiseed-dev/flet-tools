"""flet-tools の確かめ。手元でも GitHub Actions(.github/workflows/check.yml)でも、同じこれを動かす。

    python checks/check.py                 # 全部(build、python、dart)
    python checks/check.py python dart     # 入っている Flet で、Python の読み込みと Dart の analyze・test
    python checks/check.py build           # 試しのアプリ(checks/app)を flet build linux で組む
    python checks/check.py build --run 30  # 組んだアプリを 30 秒動かし、部品が出たかを見る(画面が要る)

調べる物は、リポジトリから探す:
- Flet の拡張: 一番上のフォルダーで、src/flutter/<名前>/pubspec.yaml がある物
- Flutter の部品: flutter/<名前>/pubspec.yaml

Flutter は、--flutter、環境変数 FLUTTER、入っている flet-cli が使う版(~/flutter/<版>)、PATH の
flutter の順に探す。標準ライブラリだけで書く(Flet と flet-cli は呼び出すだけ)。
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "checks" / "app"
# 試しのアプリが、部品が出たときに書く印
APP_MARKS = ["page built", "gpumap ready"]
WHAT = ["build", "python", "dart"]


def flet_extensions() -> list[Path]:
    return sorted(d for d in ROOT.iterdir()
                  if (d / "pyproject.toml").is_file() and list(d.glob("src/flutter/*/pubspec.yaml")))


def flutter_packages() -> list[Path]:
    return sorted(p.parent for p in ROOT.glob("flutter/*/pubspec.yaml"))


def python_modules(ext: Path) -> list[str]:
    return sorted(p.parent.name for p in ext.glob("src/*/__init__.py") if p.parent.name != "flutter")


def flet_info() -> dict:
    flet = shutil.which("flet") or str(Path(sys.executable).parent / "flet")
    out = subprocess.run([flet, "--version", "--json"], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def find_flutter(arg: str | None) -> str:
    if arg:
        return arg
    if os.environ.get("FLUTTER"):
        return os.environ["FLUTTER"]
    try:
        installed = Path.home() / "flutter" / flet_info()["flutter"] / "bin" / "flutter"
        if installed.is_file():
            return str(installed)
    except (OSError, subprocess.CalledProcessError, KeyError, ValueError):
        pass
    found = shutil.which("flutter")
    if not found:
        sys.exit("Flutter が見つかりません。--flutter で渡すか、先に build で flet-cli に入れさせてください")
    return found


def run(cmd: list[str], cwd: Path, env: dict | None = None) -> bool:
    print(f"\n$ {' '.join(cmd)}   ({cwd.relative_to(ROOT) if cwd.is_relative_to(ROOT) else cwd})", flush=True)
    return subprocess.run(cmd, cwd=cwd, env=env).returncode == 0


def check_python() -> list[str]:
    failed = []
    for ext in flet_extensions():
        env = dict(os.environ, PYTHONPATH=str(ext / "src"))
        for mod in python_modules(ext):
            if not run([sys.executable, "-W", "error::DeprecationWarning", "-c", f"import {mod}"], ext, env):
                failed.append(f"python {ext.name}")
    return failed


def check_dart(flutter: str) -> list[str]:
    failed = []
    dirs = [p.parent for ext in flet_extensions() for p in ext.glob("src/flutter/*/pubspec.yaml")]
    # 写しの上で動かす: pub get の .dart_tool や pubspec.lock が拡張の中に残ると、wheel に紛れ込む
    with tempfile.TemporaryDirectory() as tmp:
        for src in dirs + flutter_packages():
            d = Path(tmp) / src.relative_to(ROOT)
            shutil.copytree(src, d, ignore=shutil.ignore_patterns(".dart_tool", "build", "pubspec.lock"))
            ok = run([flutter, "pub", "get"], d) and run([flutter, "analyze"], d)
            if ok and (d / "test").is_dir():
                ok = run([flutter, "test"], d)
            if not ok:
                failed.append(f"dart {src.relative_to(ROOT)}")
    return failed


def check_build(run_seconds: int) -> list[str]:
    flet = shutil.which("flet") or str(Path(sys.executable).parent / "flet")
    # flet build は dev_packages の拡張をその場で pip に組ませ、build/ と *.egg-info を残す。
    # 前から無かった物は、組んだ後に消す(wheel に紛れ込まないように)
    leftovers = [p for ext in flet_extensions() for p in [ext / "build", *ext.glob("src/*.egg-info")]]
    before = {p for p in leftovers if p.exists()}
    ok = run([flet, "build", "linux", "--yes", "--log-format", "plain"], APP)
    for ext in flet_extensions():
        for p in [ext / "build", *ext.glob("src/*.egg-info")]:
            if p not in before:
                shutil.rmtree(p, ignore_errors=True)
    if not ok:
        return ["build checks/app"]
    if not run_seconds:
        return []
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp) / "marks.log"
        env = dict(os.environ, CHECK_APP_LOG=str(log))
        binary = APP / "build" / "linux" / "check-app"
        try:
            subprocess.run([str(binary)], cwd=binary.parent, env=env, timeout=run_seconds)
        except subprocess.TimeoutExpired:
            pass  # 動き続けていれば、時間で止める
        marks = log.read_text().splitlines() if log.exists() else []
    missing = [m for m in APP_MARKS if m not in marks]
    print(f"\n出た印: {marks}", flush=True)
    return [f"run checks/app: {m} が出ない" for m in missing]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="flet-tools の確かめ")
    parser.add_argument("what", nargs="*", choices=WHAT, help="確かめる物(無ければ全部)")
    parser.add_argument("--flutter", help="使う flutter の道(既定は flet-cli が使う版)")
    parser.add_argument("--run", type=int, default=0, metavar="SECONDS",
                        help="build の後、組んだアプリを動かして部品が出たかを見る秒数")
    args = parser.parse_args(argv)
    args.what = args.what or WHAT
    failed: list[str] = []
    if "build" in args.what:  # 先に組む: flet-cli が要る版の Flutter を入れる
        failed += check_build(args.run)
    if "python" in args.what:
        failed += check_python()
    if "dart" in args.what:
        failed += check_dart(find_flutter(args.flutter))
    print("\n" + ("通らなかった: " + ", ".join(failed) if failed else "全部通った"), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
