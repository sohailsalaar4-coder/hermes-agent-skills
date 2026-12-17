#!/usr/bin/env python3
import argparse
import subprocess
import shutil
import os
import time
import json
import sys

def snapshot_state(target_dir):
    ts = int(time.time())
    backup_path = os.path.join(target_dir, f".sandbox_backup_{ts}")
    is_git = os.path.exists(os.path.join(target_dir, ".git"))
    
    if is_git:
        # Commit or stash uncommitted changes
        subprocess.run(["git", "-C", target_dir, "add", "-A"], check=True, stdout=subprocess.DEVNULL)
        res = subprocess.run(["git", "-C", target_dir, "commit", "-m", f"sandbox-checkpoint-{ts}", "--allow-empty"], capture_output=True)
        return {"type": "git", "ref": "HEAD", "backup_path": None}
    else:
        # File zip backup
        shutil.copytree(target_dir, backup_path, ignore=shutil.ignore_patterns('.sandbox_backup_*'))
        return {"type": "dir", "ref": None, "backup_path": backup_path}

def restore_state(target_dir, checkpoint):
    if checkpoint["type"] == "git":
        subprocess.run(["git", "-C", target_dir, "reset", "--hard", "HEAD~1"], check=True, stdout=subprocess.DEVNULL)
    elif checkpoint["type"] == "dir":
        backup_path = checkpoint["backup_path"]
        if os.path.exists(backup_path):
            for item in os.listdir(target_dir):
                if item == os.path.basename(backup_path): continue
                p = os.path.join(target_dir, item)
                if os.path.isdir(p): shutil.rmtree(p)
                else: os.remove(p)
            for item in os.listdir(backup_path):
                s = os.path.join(backup_path, item)
                d = os.path.join(target_dir, item)
                if os.path.isdir(s): shutil.copytree(s, d)
                else: shutil.copy2(s, d)
            shutil.rmtree(backup_path)

def main():
    parser = argparse.ArgumentParser(description="Atomic Checkpoint & Rollback Sandbox Engine")
    parser.add_argument("--target", default=".", help="Target directory to sandbox")
    parser.add_argument("--command", required=True, help="Command to execute")
    args = parser.parse_args()

    target = os.path.abspath(args.target)
    print(f"[Sandbox] Initializing checkpoint for: {target}")
    checkpoint = snapshot_state(target)
    
    print(f"[Sandbox] Executing command: {args.command}")
    start_time = time.time()
    proc = subprocess.run(args.command, shell=True, cwd=target)
    duration = time.time() - start_time
    
    success = (proc.returncode == 0)
    
    if success:
        print(f"[Sandbox] Command succeeded in {duration:.2f}s. Keeping changes.")
        if checkpoint["type"] == "dir" and checkpoint["backup_path"] and os.path.exists(checkpoint["backup_path"]):
            shutil.rmtree(checkpoint["backup_path"])
        sys.exit(0)
    else:
        print(f"[Sandbox] Command FAILED with exit code {proc.returncode}. Rolling back...")
        restore_state(target, checkpoint)
        print("[Sandbox] Rollback complete. State restored.")
        sys.exit(1)

if __name__ == "__main__":
    main()
