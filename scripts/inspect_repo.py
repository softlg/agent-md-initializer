#!/usr/bin/env python3
"""Emit a deterministic, dependency-free inventory to guide AGENTS.md initialization."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

MARKERS = {
    "python": ["pyproject.toml", "requirements.txt", "pytest.ini", "tox.ini"],
    "node": ["package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json"],
    "java": ["pom.xml", "build.gradle", "build.gradle.kts", "gradlew"],
    "dotnet": ["*.sln", "*.csproj", "global.json"],
    "go": ["go.mod", "go.sum"],
    "rust": ["Cargo.toml", "Cargo.lock"],
}
SKIP = {".git", ".hg", ".svn", "node_modules", "target", "dist", "build", ".venv", "venv", "__pycache__"}


def files(root: Path):
    for p in root.rglob("*"):
        if any(part in SKIP for part in p.parts):
            continue
        if p.is_file():
            yield p.relative_to(root).as_posix()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", default=".", help="repository root")
    args = ap.parse_args()
    root = Path(args.path).resolve()
    names = set(files(root))
    top = sorted(p for p in names if "/" not in p)
    detected = {}
    for ecosystem, patterns in MARKERS.items():
        hits = []
        for pattern in patterns:
            if "*" in pattern:
                hits.extend(p.relative_to(root).as_posix() for p in root.glob(pattern) if p.is_file())
            elif pattern in names:
                hits.append(pattern)
        if hits:
            detected[ecosystem] = sorted(set(hits))
    instruction_files = sorted(p for p in names if Path(p).name.lower() in {"agents.md", "agent.md"})
    ci = sorted(p for p in names if p.startswith(".github/workflows/") or Path(p).name.lower() in {"jenkinsfile", ".gitlab-ci.yml"})
    print(json.dumps({"root": str(root), "top_level_files": top, "detected_ecosystems": detected,
                      "instruction_files": instruction_files, "ci_files": ci}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
