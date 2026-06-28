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

def metadata_and_security():
    t_readme = text("README.md").lower()
    readme_ok = all(x in t_readme for x in ["resumeiq","offline","cpu","sqlite"])
    t_all = (text("README.md") + text("SPEC.md") + text("CONTRIBUTING.md")).lower()
    sec_ok = all(x in t_all for x in ["offline","local","privacy"]) and "cloud" in t_all
    return readme_ok and sec_ok, "README has project metadata and offline security posture is documented"

def contributing_and_commits():
    t_contrib = text("CONTRIBUTING.md").lower()
    contrib_ok = all(x in t_contrib for x in ["semantic commits","pre-commit","local runner"])
    t_rules = text("CONTRIBUTING.md") + text("commitlint.config.cjs")
    commits_ok = all(x in t_rules for x in ["feat","fix","docs","ci","security"])
    return contrib_ok and commits_ok, "CONTRIBUTING covers workflow and semantic commit types exist"

def changelog():
    t = text("CHANGELOG.md")
    return "[Unreleased]" in t and "0.1.0" in t, "CHANGELOG has version sections"

def license_file():
    return "GPL-3.0" in text("LICENSE"), "LICENSE declares GPL-3.0"

def gitignore():
    t = text(".gitignore")
    return all(x in t for x in ["node_modules/","*.db",".env","models/*.gguf"]), ".gitignore covers common artifacts"

def precommit_and_ci():
    pre_ok = "repo: local" in text(".pre-commit-config.yaml")
    t_ci = text(".gitlab-ci.yml")
    ci_ok = all(x in t_ci for x in ["phase3_repo_audit","local","repo_audit.py --all"])
    return pre_ok and ci_ok, "pre-commit local hook exists and GitLab local runner CI configuration exists"

def issue_and_work_plan():
    t_issues = text("ISSUES.md")
    issues_ok = all(x in t_issues for x in ["Assignee","Estimate","Due Date","RI-25"])
    t_plan = text("WORK_DIVISION_PLAN.md")
    plan_ok = all(x in t_plan for x in ["Backend Developer","Frontend Developer","QA","Before lunch break"])
    return issues_ok and plan_ok, "issues include metadata and work division plan exists"

def demo_submission():
    t = text("DEMO_SUBMISSION.md")
    return all(x in t for x in ["Web/PWA","APK","CLI","Before lunch break"]), "demo submission formats exist"

def code_quality_and_secrets():
    # Markdown format check
    bad = []
    for p in ROOT.glob("*.md"):
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        if not lines or not lines[0].startswith("#"):
            bad.append(p.name)
          # check trailing whitespace
        if any(line.rstrip() != line for line in lines):
            bad.append(p.name)
    md_ok = len(bad) == 0
    
    # Secrets check
    pat = re.compile(r"(api[_-]?key|password|secret)\s*=", re.I)
    files = list(ROOT.glob("*.md")) + [ROOT / ".gitlab-ci.yml", ROOT / ".pre-commit-config.yaml"]
    bad_secrets = [p.name for p in files if p.exists() and pat.search(p.read_text(encoding="utf-8", errors="replace"))]
    secrets_ok = len(bad_secrets) == 0
    
    return md_ok and secrets_ok, "markdown formatting is clean and no obvious secrets found"

CHECKS = {
    "1-required-files": required_files,
    "2-metadata-and-security": metadata_and_security,
    "3-contributing-and-commits": contributing_and_commits,
    "4-changelog": changelog,
    "5-license": license_file,
    "6-gitignore": gitignore,
    "7-precommit-and-ci": precommit_and_ci,
    "8-issue-and-work-plan": issue_and_work_plan,
    "9-demo-submission": demo_submission,
    "10-code-quality-and-secrets": code_quality_and_secrets,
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
