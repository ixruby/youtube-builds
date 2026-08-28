#!/usr/bin/env python3
"""
Gemma 4 Model Selector
Analyzes your system hardware and recommends the best Gemma 4 model.
Cross-platform: macOS, Linux, Windows.
"""

import json
import os
import platform
import subprocess
import sys

BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
RESET = "\033[0m"

MODELS = {
    "gemma4:31b": {
        "name": "Gemma 4 31B (Dense)",
        "params": "31 billion",
        "type": "Dense (all params active)",
        "disk": "~18 GB",
        "min_vram": 24,
        "min_mac_ram": 32,
        "quality": 10,
        "speed": 5,
        "description": "Highest quality. #3 on open-source Arena benchmark. Beats 700B+ models.",
    },
    "gemma4:26b": {
        "name": "Gemma 4 26B (MoE)",
        "params": "26 billion (sparse)",
        "type": "Mixture of Experts",
        "disk": "~15 GB",
        "min_vram": 16,
        "min_mac_ram": 16,
        "quality": 9,
        "speed": 7,
        "description": "Fast + capable. Comparable to Qwen 2.5 (1.1T params) at fraction of size.",
    },
    "gemma4:e4b": {
        "name": "Gemma 4 E4B (Effective 4B)",
        "params": "Effective 4 billion",
        "type": "Mixture of Experts (edge)",
        "disk": "3.6 GB",
        "min_vram": 6,
        "min_mac_ram": 8,
        "quality": 6,
        "speed": 9,
        "description": "Phone/tablet capable. Generates usable web components. ~30 tok/s on phone.",
    },
    "gemma4:e2b": {
        "name": "Gemma 4 E2B (Effective 2B)",
        "params": "Effective 2 billion",
        "type": "Mixture of Experts (edge)",
        "disk": "2.5 GB",
        "min_vram": 4,
        "min_mac_ram": 4,
        "quality": 4,
        "speed": 10,
        "description": "Smallest and fastest. Real-time multimodal. Good for basic tasks.",
    },
}


def get_system_info():
    """Detect system hardware."""
    info = {
        "os": platform.system(),
        "arch": platform.machine(),
        "is_apple_silicon": False,
        "ram_gb": 0,
        "gpu_name": None,
        "vram_gb": 0,
    }

    system = platform.system()

    if system == "Darwin":
        # macOS
        try:
            mem_bytes = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"]).decode().strip())
            info["ram_gb"] = mem_bytes // (1024**3)
        except Exception:
            info["ram_gb"] = 8

        info["is_apple_silicon"] = platform.machine() == "arm64"

        if info["is_apple_silicon"]:
            info["gpu_name"] = "Apple Silicon (unified memory)"
            info["vram_gb"] = info["ram_gb"]  # Shared memory

    elif system == "Linux":
        # Linux
        try:
            with open("/proc/meminfo") as f:
                for line in f:
                    if line.startswith("MemTotal"):
                        mem_kb = int(line.split()[1])
                        info["ram_gb"] = mem_kb // (1024 * 1024)
                        break
        except Exception:
            info["ram_gb"] = 8

        # Check for Nvidia GPU
        try:
            output = subprocess.check_output(
                ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
                stderr=subprocess.DEVNULL
            ).decode().strip()
            if output:
                parts = output.split(", ")
                info["gpu_name"] = parts[0]
                info["vram_gb"] = int(parts[1]) // 1024
        except Exception:
            pass

    elif system == "Windows":
        # Windows
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            c_ulonglong = ctypes.c_ulonglong
            mem = c_ulonglong(0)
            kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(mem))
            info["ram_gb"] = mem.value // (1024 * 1024)
        except Exception:
            try:
                output = subprocess.check_output(
                    ["wmic", "ComputerSystem", "get", "TotalPhysicalMemory"],
                    stderr=subprocess.DEVNULL
                ).decode()
                for line in output.strip().split("\n"):
                    line = line.strip()
                    if line.isdigit():
                        info["ram_gb"] = int(line) // (1024**3)
                        break
            except Exception:
                info["ram_gb"] = 8

        # Check for Nvidia GPU
        try:
            output = subprocess.check_output(
                ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
                stderr=subprocess.DEVNULL
            ).decode().strip()
            if output:
                parts = output.split(", ")
                info["gpu_name"] = parts[0]
                info["vram_gb"] = int(parts[1]) // 1024
        except Exception:
            pass

    return info


def recommend_models(info):
    """Recommend models based on system info."""
    available_memory = info["vram_gb"] if info["vram_gb"] > 0 else 0

    if info["is_apple_silicon"]:
        # Apple Silicon uses unified memory
        available_memory = info["ram_gb"]
        memory_type = "unified RAM"
    elif info["gpu_name"]:
        memory_type = "GPU VRAM"
    else:
        # No discrete GPU, use RAM (will be slow)
        available_memory = info["ram_gb"]
        memory_type = "system RAM (no GPU -- will be slow)"

    recommendations = []
    for model_id, model in MODELS.items():
        if info["is_apple_silicon"]:
            can_run = info["ram_gb"] >= model["min_mac_ram"]
        elif info["gpu_name"]:
            can_run = info["vram_gb"] >= model["min_vram"]
        else:
            can_run = info["ram_gb"] >= model["min_mac_ram"]  # Use Mac thresholds as approximation

        recommendations.append({
            "model_id": model_id,
            "can_run": can_run,
            **model,
        })

    return recommendations, available_memory, memory_type


def main():
    print(f"{BOLD}{CYAN}")
    print("=============================================")
    print("  Gemma 4 Model Selector")
    print("=============================================")
    print(f"{RESET}")

    # Detect hardware
    print(f"{BOLD}Detecting hardware...{RESET}\n")
    info = get_system_info()

    print(f"  OS: {CYAN}{info['os']}{RESET}")
    print(f"  Architecture: {CYAN}{info['arch']}{RESET}")
    print(f"  System RAM: {CYAN}{info['ram_gb']} GB{RESET}")

    if info["is_apple_silicon"]:
        print(f"  Apple Silicon: {GREEN}Yes (unified memory){RESET}")
    elif info["gpu_name"]:
        print(f"  GPU: {GREEN}{info['gpu_name']}{RESET}")
        print(f"  VRAM: {CYAN}{info['vram_gb']} GB{RESET}")
    else:
        print(f"  GPU: {YELLOW}Not detected (Nvidia){RESET}")

    # Recommend models
    recommendations, available_mem, mem_type = recommend_models(info)
    best_model = None

    print(f"\n  Available for inference: {CYAN}{available_mem} GB{RESET} ({mem_type})")
    print()

    print(f"{BOLD}Model Recommendations:{RESET}\n")

    for rec in recommendations:
        if rec["can_run"]:
            status = f"{GREEN}CAN RUN{RESET}"
            if best_model is None:
                best_model = rec
                status = f"{GREEN}RECOMMENDED{RESET}"
        else:
            status = f"{RED}Too large{RESET}"

        quality_bar = "#" * rec["quality"] + "." * (10 - rec["quality"])
        speed_bar = "#" * rec["speed"] + "." * (10 - rec["speed"])

        print(f"  {BOLD}{rec['name']}{RESET} [{status}]")
        print(f"    Parameters: {rec['params']}")
        print(f"    Architecture: {rec['type']}")
        print(f"    Disk space: {rec['disk']}")
        print(f"    Quality:  [{GREEN}{quality_bar}{RESET}] {rec['quality']}/10")
        print(f"    Speed:    [{CYAN}{speed_bar}{RESET}] {rec['speed']}/10")
        print(f"    {DIM}{rec['description']}{RESET}" if (DIM := "\033[2m") else "")
        print()

    # Final recommendation
    if best_model:
        print(f"{BOLD}{CYAN}=============================================")
        print(f"  Best model for your system:")
        print(f"  {best_model['name']}")
        print(f"============================================={RESET}")
        print()
        print(f"  Install command:")
        print(f"    {CYAN}ollama pull {best_model['model_id']}{RESET}")
        print()
        print(f"  Run command:")
        print(f"    {CYAN}ollama run {best_model['model_id']}{RESET}")
        print()
    else:
        print(f"{RED}Your system may not have enough memory for any Gemma 4 model.{RESET}")
        print(f"Consider using the Google AI Edge Gallery app on your phone instead.")
        print()


if __name__ == "__main__":
    main()
