#!/usr/bin/env python3
"""Generate docs/ECOSYSTEM.md from build/ecosystem.csv + build/modules-*.csv.

Usage: python3 build/generate-ecosystem.py [--dry-run]

Source files:
  build/ecosystem.csv          — name, tier, github-repo, description
  build/modules-core.csv       — dependency graph (core repos)
  build/modules-applications.csv — dependency graph (application repos)
  docs/pipeline.yaml           — build levels (optional, for build order)
"""
import csv
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)

def load_ecosystem():
    rows = []
    with open(os.path.join(SCRIPT_DIR, 'ecosystem.csv')) as f:
        for row in csv.reader(f):
            if not row or row[0].startswith('#'):
                continue
            name, tier, github_repo, description = row[0], row[1], row[2], row[3]
            rows.append({'name': name, 'tier': tier, 'repo': github_repo, 'desc': description})
    return rows

def load_deps():
    deps = {}
    for csv_file in ['modules-core.csv', 'modules-applications.csv']:
        path = os.path.join(SCRIPT_DIR, csv_file)
        if not os.path.exists(path):
            continue
        with open(path) as f:
            for row in csv.reader(f):
                if not row or row[0].startswith('#'):
                    continue
                name = row[0]
                dep_list = [d for d in row[1:] if d]
                deps[name] = dep_list
    return deps

def load_pipeline():
    try:
        import yaml
        path = os.path.join(ROOT, 'docs', 'pipeline.yaml')
        if not os.path.exists(path):
            # Try casehub-all location
            for alt in [os.path.join(ROOT, '..', 'casehub-all', 'docs', 'pipeline.yaml')]:
                if os.path.exists(alt):
                    path = alt
                    break
        if not os.path.exists(path):
            return None
        with open(path) as f:
            return yaml.safe_load(f)
    except ImportError:
        return None

def generate():
    repos = load_ecosystem()
    deps = load_deps()
    pipeline = load_pipeline()

    tiers = {
        'foundation': 'Zero-dep or platform-only libraries. These define the core abstractions\nthat everything else builds on.',
        'orchestration': 'The case management and execution engine.',
        'integration': 'Wire foundation libraries into runtimes and bridge external systems.',
        'application': 'End-user applications built on the platform.',
    }
    tier_names = {
        'foundation': 'Foundation',
        'orchestration': 'Orchestration',
        'integration': 'Integration',
        'application': 'Applications',
    }

    lines = []
    lines.append('# CaseHub Ecosystem')
    lines.append('')
    lines.append(f'{len(repos)} repos across four tiers — accountable multi-agent AI systems.')
    lines.append('')
    lines.append('All repos use [overunity](https://github.com/mdproctor/overunity) CI.')
    lines.append('Pipeline build: [casehub-all](https://github.com/casehubio/casehub-all) •')
    lines.append('Dashboard: [casehub.org/casehub-all](https://casehub.org/casehub-all/)')
    lines.append('')
    lines.append('<!-- Generated from build/ecosystem.csv — do not edit directly.')
    lines.append('     Regenerate: python3 build/generate-ecosystem.py -->')
    lines.append('')

    for tier_key in ['foundation', 'orchestration', 'integration', 'application']:
        tier_repos = [r for r in repos if r['tier'] == tier_key]
        if not tier_repos:
            continue

        lines.append(f'## {tier_names[tier_key]}')
        lines.append('')
        lines.append(tiers[tier_key])
        lines.append('')
        lines.append('| Repo | Description | Remote | Deps |')
        lines.append('|------|-------------|--------|------|')

        for r in tier_repos:
            repo_deps = deps.get(r['name'], [])
            dep_str = ', '.join(repo_deps[:4])
            if len(repo_deps) > 4:
                dep_str += f' +{len(repo_deps) - 4}'
            if not dep_str:
                dep_str = '—'
            remote = f'[{r["repo"]}](https://github.com/{r["repo"]})'
            lines.append(f'| `casehub-{r["name"]}`' if r['name'] not in ('casehub-mosaic', 'casehub-langchain4j') else f'| `{r["name"]}`')
            # Fix: build the full line
            name_col = f'`casehub-{r["name"]}`' if r['name'] not in ('casehub-mosaic', 'casehub-langchain4j') else f'`{r["name"]}`'
            lines[-1] = f'| {name_col} | {r["desc"]} | {remote} | {dep_str} |'

        lines.append('')

    # Build order section
    if pipeline:
        lines.append('## Build Order')
        lines.append('')
        lines.append('The pipeline build order in [casehub-all](https://github.com/casehubio/casehub-all):')
        lines.append('')
        lines.append('```')
        for level in pipeline.get('levels', []):
            level_id = level.get('id', '?')
            stacks = level.get('stacks', level.get('repos', []))
            all_repos_in_level = []
            for s in stacks:
                if isinstance(s, list):
                    all_repos_in_level.extend(s)
                elif isinstance(s, dict):
                    all_repos_in_level.extend(s.get('repos', []))
                else:
                    all_repos_in_level.append(s)
            lines.append(f'{level_id}: {", ".join(all_repos_in_level)}')
        lines.append('```')
        lines.append('')

    # CI architecture section
    lines.append('## CI Architecture')
    lines.append('')
    lines.append('Each repo runs overunity CI in two modes:')
    lines.append('')
    lines.append('**Pipeline mode** (`casehub-all`): all repos built from source in')
    lines.append('dependency order. One workflow run, one repo. Compile-first with')
    lines.append('per-level async testing.')
    lines.append('')
    lines.append('**Individual mode** (each repo): single-repo build triggered by push')
    lines.append('or cascade dispatch. Uses `cache-source: casehubio/casehub-all` to')
    lines.append('download the pipeline\'s warm cache on cache miss — this provides')
    lines.append('parent POMs, platform libraries, and all third-party deps without')
    lines.append('needing a registry publish.')
    lines.append('')
    lines.append('See [overunity docs](https://github.com/mdproctor/overunity/tree/main/docs)')
    lines.append('for full CI architecture documentation.')
    lines.append('')

    return '\n'.join(lines)

if __name__ == '__main__':
    content = generate()
    output_path = os.path.join(ROOT, 'docs', 'ECOSYSTEM.md')
    if '--dry-run' in sys.argv:
        print(content)
    else:
        with open(output_path, 'w') as f:
            f.write(content)
        print(f'Generated {output_path} ({len(content)} bytes)')
