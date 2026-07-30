# runtime_hook_onefile.py
# -*- coding: utf-8 -*-
import os
import sys

def add_dll_dir(path: str):
    if not path or not os.path.isdir(path):
        return

    # Python 3.8+ trên Windows cần add_dll_directory để native DLL được load đúng.
    try:
        os.add_dll_directory(path)
    except Exception:
        pass

    # Fallback cho một số DLL vẫn đọc PATH.
    os.environ["PATH"] = path + os.pathsep + os.environ.get("PATH", "")

if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    base = sys._MEIPASS

    candidate_dirs = [
        base,
        os.path.join(base, "onnxruntime"),
        os.path.join(base, "onnxruntime", "capi"),
    ]

    for d in candidate_dirs:
        add_dll_dir(d)