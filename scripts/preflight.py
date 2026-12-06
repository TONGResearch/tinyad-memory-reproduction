"""Read-only host probe; does not install tools or claim board/GPU readiness."""
import argparse
import ctypes
import datetime as dt
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys


def capture(command):
    try:
        p = subprocess.run(command, capture_output=True, timeout=15)
        return {"exit_code": p.returncode,
                "stdout": p.stdout.decode("utf-8", errors="replace").strip(),
                "stderr": p.stderr.decode("utf-8", errors="replace").strip()}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"error_type": type(error).__name__}


def memory():
    if os.name != "nt":
        return {"physical_bytes": None, "note": "Windows Win32 probe only"}
    from ctypes import wintypes
    class Status(ctypes.Structure):
        _fields_ = [("length", wintypes.DWORD), ("load", wintypes.DWORD)] + [
            (name, ctypes.c_ulonglong) for name in
            ("physical", "available", "pagefile", "available_pagefile", "virtual",
             "available_virtual", "reserved")]
    status = Status()
    status.length = ctypes.sizeof(status)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        return {"error": "GlobalMemoryStatusEx failed"}
    return {"physical_bytes": status.physical, "available_bytes": status.available}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output exists; choose a new receipt path")
    cpu = platform.processor()
    if os.name == "nt":
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                           r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            cpu = winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    versions = {}
    for package in ("numpy", "tensorflow", "torch", "scipy"):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    root = Path(__file__).resolve().parents[1]
    usage = shutil.disk_usage(root)
    report = {
        "kind": "preparation_host_inventory_not_experiment",
        "recorded_at": dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(),
        "timezone": "Asia/Shanghai", "platform": platform.platform(),
        "cpu": cpu, "logical_processors": os.cpu_count(), "memory": memory(),
        "workspace_disk_free_bytes": usage.free, "python": platform.python_version(),
        "packages_in_this_interpreter": versions,
        "tools_on_path": {name: bool(shutil.which(name)) for name in
                          ("git", "arm-none-eabi-gcc", "STM32_Programmer_CLI", "STM32CubeIDE")},
        "gpu_driver_probe": capture(["nvidia-smi", "--query-gpu=name,driver_version,memory.total",
                                     "--format=csv,noheader"]),
        "cuda_framework_execution_verified": False, "board_connection_verified": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "PATH inventory does not prove a tool is absent from the whole machine",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
