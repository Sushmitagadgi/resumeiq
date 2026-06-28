from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def text(path):
    return (ROOT / path).read_text(encoding="utf-8", errors="replace")

def has(path):
    return (ROOT / path).exists()

def required_files():
    files = ["README.md","SPEC.md","ISSUES.md","WORK_DIVISION_PLAN.md","DEMO_SUBMISSION.md","CONTRIBUTING.md","CHANGELOG.md","LICENSE",".gitignore",".pre-commit-config.yaml",".gitlab-ci.yml","commitlint.config.cjs"]
    missing = [f for f in files if not has(f)]
    return not missing, "required metadata files exist" if not missing else "missing " + ", ".join(missing)

def readme_metadata():
    t = text("README.md").lower()
    return all(x in t for x in ["resumeiq","offline","cpu","sqlite"]), "README has project metadata"

def contributing():
    t = text("CONTRIBUTING.md").lower()
    return all(x in t for x in ["semantic commits","pre-commit","local runner"]), "CONTRIBUTING covers workflow"

def changelog():
    t = text("CHANGELOG.md")
    return "[Unreleased]" in t and "0.1.0" in t, "CHANGELOG has version sections"

def license_file():
    return "GPL-3.0" in text("LICENSE"), "LICENSE declares GPL-3.0"

def gitignore():
    t = text(".gitignore")
    return all(x in t for x in ["node_modules/","*.db",".env","models/*.gguf"]), ".gitignore covers common artifacts"

def precommit():
    return "repo: local" in text(".pre-commit-config.yaml"), "pre-commit local hook exists"

def gitlab_ci():
    t = text(".gitlab-ci.yml")
    return all(x in t for x in ["phase3_repo_audit","local","repo_audit.py --all"]), "GitLab local runner CI exists"

def issue_fields():
    t = text("ISSUES.md")
    return all(x in t for x in ["Assignee","Estimate","Due Date","RI-25"]), "issues include owner, estimate, due date"

def work_plan():
    t = text("WORK_DIVISION_PLAN.md")
    return all(x in t for x in ["Backend Developer","Frontend Developer","QA","Before lunch break"]), "work division and due timing exist"

def demo_submission():
    t = text("DEMO_SUBMISSION.md")
    return all(x in t for x in ["Web/PWA","APK","CLI","Before lunch break"]), "demo submission formats exist"

def security():
    t = (text("README.md") + text("SPEC.md") + text("CONTRIBUTING.md")).lower()
    return all(x in t for x in ["offline","local","privacy"]) and "cloud" in t, "offline security posture documented"

def semantic_commits():
    t = text("CONTRIBUTING.md") + text("commitlint.config.cjs")
    return all(x in t for x in ["feat","fix","docs","ci","security"]), "semantic commit types exist"

def markdown_format():
    bad = []
    for p in ROOT.glob("*.md"):
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        if not lines or not lines[0].startswith("#"):
            bad.append(p.name)
        if any(line.rstrip() != line for line in lines):
            bad.append(p.name)
    return not bad, "markdown headings/trailing whitespace clean" if not bad else "format issues " + ", ".join(sorted(set(bad)))

def no_secrets():
    pat = re.compile(r"(api[_-]?key|password|secret)\s*=", re.I)
    files = list(ROOT.glob("*.md")) + [ROOT / ".gitlab-ci.yml", ROOT / ".pre-commit-config.yaml"]
    bad = [p.name for p in files if p.exists() and pat.search(p.read_text(encoding="utf-8", errors="replace"))]
    return not bad, "no obvious secrets found" if not bad else "secret-like text in " + ", ".join(bad)

CHECKS = {
    "required-files": required_files,
    "metadata": readme_metadata,
    "contributing": contributing,
    "changelog": changelog,
    "license": license_file,
    "gitignore": gitignore,
    "precommit": precommit,
    "gitlab-ci": gitlab_ci,
    "issue-fields": issue_fields,
    "work-plan": work_plan,
    "demo-submission": demo_submission,
    "security": security,
    "semantic-commits": semantic_commits,
    "markdown-format": markdown_format,
    "no-secrets": no_secrets,
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    parser.add_argument("checks", nargs="*", choices=sorted(CHECKS))
    args = parser.parse_args()
    names = sorted(CHECKS) if args.all or not args.checks else args.checks
    ok_count = 0
    for name in names:
        ok, msg = CHECKS[name]()
        print(("PASS" if ok else "FAIL") + f" {name}: {msg}")
        ok_count += int(ok)
    print(f"\n{ok_count}/{len(names)} checks passed")
    return 0 if ok_count == len(names) else 1

if __name__ == "__main__":
    sys.exit(main())
