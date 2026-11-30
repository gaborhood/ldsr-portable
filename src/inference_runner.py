# LDSR (v2.4.8) — Portable CUDA / FP8 Inference Launcher (build 406873d5)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "LDSR",
    "version": "v2.4.8",
    "build_id": "406873d5",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7864,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
