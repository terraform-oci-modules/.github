#!/usr/bin/env python3
"""Keep every repository in the organization on the same settings, driven by modules.json.

Per module repo:
  - description, homepage (Terraform Registry page when "registry" is true, else the GitHub repo), topics
  - merge settings: squash only, commit title from the PR title, delete branches after merge
  - features: issues on; wiki, projects and discussions off
  - security: secret scanning with push protection, Dependabot alerts and security updates,
    private vulnerability reporting
  - a "main" ruleset on the default branch: pull request required (no approvals, squash only),
    linear history, the "Max TF pre-commit" and three "Mock tests" checks, no force pushes or deletion; repository admins
    may bypass, so the release workflow can push its CHANGELOG commit
The .github repo gets the same merge, feature, security and ruleset settings, without the
required check (it has no CI).

Shows what would change by default; pass --apply to change it (needs gh logged in as an org owner).
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORG = "terraform-oci-modules"
REQUIRED_CHECKS = [
    "Max TF pre-commit",
    "Mock tests (Terraform min)",
    "Mock tests (Terraform latest)",
    "Mock tests (OpenTofu latest)",
]
ADMIN_ROLE = 5  # GitHub's id for the built-in repository "admin" role

REPO_SETTINGS = {
    "allow_squash_merge": True,
    "allow_merge_commit": False,
    "allow_rebase_merge": False,
    "squash_merge_commit_title": "PR_TITLE",
    "squash_merge_commit_message": "PR_BODY",
    "delete_branch_on_merge": True,
    "allow_update_branch": True,
    "allow_auto_merge": True,
    "has_issues": True,
    "has_wiki": False,
    "has_projects": False,
    "has_discussions": False,
}
SECURITY = {
    "secret_scanning": "enabled",
    "secret_scanning_push_protection": "enabled",
}


def gh(*args, data=None):
    res = subprocess.run(["gh", *args], input=json.dumps(data) if data is not None else None,
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args)}: {res.stderr.strip() or res.stdout.strip()}")
    return res.stdout


def api(path, method="GET", data=None):
    args = ["api", "-X", method, path, "-H", "Accept: application/vnd.github+json"]
    if data is not None:
        args += ["--input", "-"]
    out = gh(*args, data=data)
    return json.loads(out) if out.strip() else None


def enabled(path):
    """GET endpoints that answer 204 when a feature is on and 404 when it is off."""
    try:
        api(path)
        return True
    except RuntimeError:
        return False


def ruleset(with_check):
    rules = [
        {"type": "deletion"},
        {"type": "non_fast_forward"},
        {"type": "required_linear_history"},
        {"type": "pull_request", "parameters": {
            "required_approving_review_count": 0,
            "dismiss_stale_reviews_on_push": False,
            "require_code_owner_review": False,
            "require_last_push_approval": False,
            "required_review_thread_resolution": False,
            "allowed_merge_methods": ["squash"],
        }},
    ]
    if with_check:
        rules.append({"type": "required_status_checks", "parameters": {
            "strict_required_status_checks_policy": False,
            "required_status_checks": [{"context": c} for c in REQUIRED_CHECKS],
        }})
    return {
        "name": "main",
        "target": "branch",
        "enforcement": "active",
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "bypass_actors": [{"actor_id": ADMIN_ROLE, "actor_type": "RepositoryRole", "bypass_mode": "always"}],
        "rules": rules,
    }


def norm_rules(rules, like=None):
    """Rules as comparable strings. With `like`, keep only the parameters `like` sets, since
    GitHub stores extra defaults (dismissal_restriction, do_not_enforce_on_create and so on)."""
    keys = {r["type"]: set((r.get("parameters") or {}).keys()) for r in (like or rules)}
    out = []
    for r in rules:
        params = {k: v for k, v in (r.get("parameters") or {}).items() if k in keys.get(r["type"], set())}
        out.append(json.dumps({"type": r["type"], "parameters": params}, sort_keys=True))
    return sorted(out)


def sync(repo, want, apply):
    """want: dict with description/homepage/topics (optional) and with_check."""
    changes = []
    cur = api(f"repos/{repo}")

    patch = {}
    for key in ("description", "homepage"):
        if key in want and (cur.get(key) or "") != want[key]:
            patch[key] = want[key]
            changes.append(f"{key}: {cur.get(key) or '(none)'} -> {want[key]}")
    for key, val in REPO_SETTINGS.items():
        if cur.get(key) != val:
            patch[key] = val
            changes.append(f"{key}: {cur.get(key)} -> {val}")
    sec = cur.get("security_and_analysis") or {}
    sec_patch = {k: {"status": v} for k, v in SECURITY.items() if (sec.get(k) or {}).get("status") != v}
    for k, v in sec_patch.items():
        changes.append(f"{k}: {(sec.get(k) or {}).get('status', '(unknown)')} -> {v['status']}")
    if sec_patch:
        patch["security_and_analysis"] = sec_patch
    if apply and patch:
        api(f"repos/{repo}", "PATCH", patch)

    if "topics" in want:
        have = sorted(cur.get("topics") or [])
        if have != want["topics"]:
            changes.append(f"topics: {have or '(none)'} -> {want['topics']}")
            if apply:
                api(f"repos/{repo}/topics", "PUT", {"names": want["topics"]})

    for name, path in (("dependabot alerts", "vulnerability-alerts"),
                       ("private vulnerability reporting", "private-vulnerability-reporting")):
        if path == "private-vulnerability-reporting":
            on = (api(f"repos/{repo}/{path}") or {}).get("enabled", False)
        else:
            on = enabled(f"repos/{repo}/{path}")
        if not on:
            changes.append(f"{name}: off -> on")
            if apply:
                api(f"repos/{repo}/{path}", "PUT")
    # Security updates need alerts on first, so check them after alerts.
    fixes = api(f"repos/{repo}/automated-security-fixes") if enabled(f"repos/{repo}/vulnerability-alerts") else None
    if not (fixes or {}).get("enabled"):
        changes.append("dependabot security updates: off -> on")
        if apply:
            api(f"repos/{repo}/automated-security-fixes", "PUT")

    body = ruleset(want["with_check"])
    existing = [r for r in api(f"repos/{repo}/rulesets") or [] if r["name"] == "main"]
    if not existing:
        changes.append("ruleset main: create")
        if apply:
            api(f"repos/{repo}/rulesets", "POST", body)
    else:
        full = api(f"repos/{repo}/rulesets/{existing[0]['id']}")
        same = (full.get("enforcement") == body["enforcement"]
                and full.get("conditions") == body["conditions"]
                and [(a["actor_id"], a["actor_type"], a["bypass_mode"]) for a in full.get("bypass_actors") or []]
                == [(a["actor_id"], a["actor_type"], a["bypass_mode"]) for a in body["bypass_actors"]]
                and norm_rules(full.get("rules") or [], body["rules"]) == norm_rules(body["rules"]))
        if not same:
            changes.append("ruleset main: update")
            if apply:
                api(f"repos/{repo}/rulesets/{existing[0]['id']}", "PUT", body)
    return changes


def main():
    apply = "--apply" in sys.argv[1:]
    with open(os.path.join(ROOT, "modules.json")) as fh:
        data = json.load(fh)
    targets = [(f"{ORG}/.github", {"with_check": False})]
    for m in data["modules"]:
        topics = sorted(dict.fromkeys(data["topics"] + m.get("topics", [])))
        if len(topics) > 20:
            raise SystemExit(f"terraform-oci-{m['name']}: GitHub allows at most 20 topics, got {len(topics)}")
        targets.append((f"{ORG}/terraform-oci-{m['name']}", {
            "description": m["description"],
            "homepage": (f"https://registry.terraform.io/modules/{ORG}/{m['name']}/oci" if m["registry"]
                         else f"https://github.com/{ORG}/terraform-oci-{m['name']}"),
            "topics": topics,
            "with_check": True,
        }))
    total = 0
    for repo, want in targets:
        changes = sync(repo, want, apply)
        total += len(changes)
        for c in changes:
            print(f"{repo}: {c}")
    if not total:
        print("All repos match modules.json.")
    elif not apply:
        print(f"\n{total} change(s) shown. Nothing was changed; rerun with --apply to make them.")


if __name__ == "__main__":
    main()
