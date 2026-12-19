#!/usr/bin/env python3
"""Keep each module repo's topics and homepage in step with modules.json.

Topics: the shared list in modules.json plus the module's own.
Homepage: its Terraform Registry page when "registry" is true, otherwise the GitHub repo.

Shows what would change by default; pass --apply to change it on GitHub (needs gh, logged in
with admin rights on the repos). Descriptions are left alone.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORG = "terraform-oci-modules"


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def main():
    apply = "--apply" in sys.argv[1:]
    with open(os.path.join(ROOT, "modules.json")) as fh:
        data = json.load(fh)
    changes = 0
    for m in data["modules"]:
        repo = f"{ORG}/terraform-oci-{m['name']}"
        want_topics = sorted(dict.fromkeys(data["topics"] + m.get("topics", [])))
        if len(want_topics) > 20:
            raise SystemExit(f"{repo}: GitHub allows at most 20 topics, got {len(want_topics)}")
        want_home = (f"https://registry.terraform.io/modules/{ORG}/{m['name']}/oci" if m["registry"]
                     else f"https://github.com/{repo}")
        cur = json.loads(gh("repo", "view", repo, "--json", "repositoryTopics,homepageUrl"))
        have_topics = sorted(t["name"] for t in (cur.get("repositoryTopics") or []))
        if have_topics != want_topics:
            changes += 1
            print(f"{repo}: topics {have_topics or '(none)'} -> {want_topics}")
            if apply:
                gh("api", "-X", "PUT", f"repos/{repo}/topics", "-H", "Accept: application/vnd.github+json",
                   *[a for t in want_topics for a in ("-f", f"names[]={t}")])
        if cur.get("homepageUrl") != want_home:
            changes += 1
            print(f"{repo}: homepage {cur.get('homepageUrl') or '(none)'} -> {want_home}")
            if apply:
                gh("repo", "edit", repo, "--homepage", want_home)
    if not changes:
        print("All repos match modules.json.")
    elif not apply:
        print(f"\n{changes} change(s) shown. Nothing was changed; rerun with --apply to make them.")


if __name__ == "__main__":
    main()
