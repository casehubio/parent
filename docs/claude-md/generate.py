#!/usr/bin/env python3
"""Generate CLAUDE.md files from platform.yaml + per-repo claude-md.yaml.

Usage:
    # From any repo (finds parent automatically):
    python3 ../parent/docs/claude-md/generate.py

    # Generate for a specific repo:
    python3 ../parent/docs/claude-md/generate.py --repo aml

    # Generate all repos (run from parent):
    python3 docs/claude-md/generate.py --all

    # Dry run (print to stdout):
    python3 ../parent/docs/claude-md/generate.py --dry-run
"""

import argparse
import os
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined
except ImportError:
    sys.exit("Jinja2 required: pip install jinja2")


def find_parent_dir():
    script_dir = Path(__file__).resolve().parent
    return script_dir


def load_platform(parent_dir):
    platform_path = parent_dir / "platform.yaml"
    with open(platform_path) as f:
        return yaml.safe_load(f)


def load_repo_yaml(repo_dir):
    yaml_path = repo_dir / "claude-md.yaml"
    if not yaml_path.exists():
        return None
    with open(yaml_path) as f:
        return yaml.safe_load(f)


def build_tier_summary(platform_data):
    tiers = platform_data["tiers"]
    summary = {}
    for tier_name, repos in tiers.items():
        summary[tier_name] = list(repos.keys())
    return summary


def find_repo_tier(platform_data, repo_key):
    for tier_name, repos in platform_data["tiers"].items():
        if repo_key in repos:
            return tier_name
    return "unknown"


def get_repo_description(platform_data, repo_key):
    for tier_name, repos in platform_data["tiers"].items():
        if repo_key in repos:
            return repos[repo_key]
    return ""


def render(platform_data, repo_data, template_env):
    template = template_env.get_template("template.md")

    repo_key = repo_data.get("repo_key", "")
    is_parent = repo_key == "parent"

    tier_summary = build_tier_summary(platform_data)

    platform_desc = get_repo_description(platform_data, repo_key)
    repo_desc = repo_data.get("description", platform_desc)

    context = {
        "name": repo_data.get("name", ""),
        "description": repo_desc,
        "is_parent": is_parent,
        "platform": platform_data["platform"],
        "tiers": tier_summary,
        "tier": find_repo_tier(platform_data, repo_key),
        "project_type": repo_data.get("project_type", "java"),
        "stack": repo_data.get("stack", ""),
        "role": repo_data.get("role", ""),
        "github": repo_data.get("github", ""),
        "work_tracking": repo_data.get("work_tracking", False),
        "routing": repo_data.get("routing", []),
        "documentation_index": repo_data.get("documentation_index", []),
        "build": repo_data.get("build", {"commands": [], "notes": []}),
        "repo_sections": repo_data.get("repo_sections", []),
        "critical_gotchas": repo_data.get("critical_gotchas", []),
        "shared": platform_data.get("shared", {}),
    }

    rendered = template.render(**context)
    lines = rendered.split("\n")
    cleaned = []
    blank_count = 0
    for line in lines:
        if line.strip() == "":
            blank_count += 1
            if blank_count <= 2:
                cleaned.append(line)
        else:
            blank_count = 0
            cleaned.append(line)

    while cleaned and cleaned[-1].strip() == "":
        cleaned.pop()
    cleaned.append("")

    return "\n".join(cleaned)


def find_repos_root(parent_dir):
    """Find the directory containing all repo clones (sibling to parent)."""
    return parent_dir.parent.parent.parent


def find_repos(repos_root):
    repos = []
    for claude_yaml in sorted(repos_root.glob("*/claude-md.yaml")):
        repos.append(claude_yaml.parent)
    return repos


def main():
    parser = argparse.ArgumentParser(description="Generate CLAUDE.md from YAML")
    parser.add_argument("--repo", help="Generate for a specific repo directory name")
    parser.add_argument("--all", action="store_true", help="Generate for all repos with claude-md.yaml")
    parser.add_argument("--dry-run", action="store_true", help="Print to stdout instead of writing")
    parser.add_argument("--parent-dir", help="Path to parent docs/claude-md/ directory")
    parser.add_argument("--repos-root", help="Path to directory containing all repo clones")
    args = parser.parse_args()

    parent_dir = Path(args.parent_dir) if args.parent_dir else find_parent_dir()
    repos_root = Path(args.repos_root) if args.repos_root else find_repos_root(parent_dir)
    platform_data = load_platform(parent_dir)

    template_env = Environment(
        loader=FileSystemLoader(str(parent_dir)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )

    if args.all:
        repos = find_repos(repos_root)
        if not repos:
            sys.exit(f"No repos with claude-md.yaml found under {repos_root}")
        for repo_dir in repos:
            repo_data = load_repo_yaml(repo_dir)
            if repo_data is None:
                continue
            output = render(platform_data, repo_data, template_env)
            output_path = repo_dir / "CLAUDE.md"
            if args.dry_run:
                print(f"=== {repo_dir.name} ({len(output.splitlines())} lines) ===")
                print(output)
            else:
                output_path.write_text(output)
                print(f"{repo_dir.name}: {len(output.splitlines())} lines -> {output_path}")
    elif args.repo:
        repo_dir = repos_root / args.repo
        if not repo_dir.exists():
            sys.exit(f"Repo directory not found: {repo_dir}")
        repo_data = load_repo_yaml(repo_dir)
        if repo_data is None:
            sys.exit(f"No claude-md.yaml found in {repo_dir}")
        output = render(platform_data, repo_data, template_env)
        output_path = repo_dir / "CLAUDE.md"
        if args.dry_run:
            print(output)
        else:
            output_path.write_text(output)
            print(f"{args.repo}: {len(output.splitlines())} lines -> {output_path}")
    else:
        cwd = Path.cwd()
        repo_data = load_repo_yaml(cwd)
        if repo_data is None:
            sys.exit(f"No claude-md.yaml found in {cwd}")
        output = render(platform_data, repo_data, template_env)
        output_path = cwd / "CLAUDE.md"
        if args.dry_run:
            print(output)
        else:
            output_path.write_text(output)
            print(f"{cwd.name}: {len(output.splitlines())} lines -> {output_path}")


if __name__ == "__main__":
    main()
