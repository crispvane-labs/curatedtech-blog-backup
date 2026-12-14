#!/usr/bin/env python3
"""Weekly zero-PII backup runner for www.curatedtech.au -> crispvane-labs/curatedtech-blog-backup."""

import datetime
import json
import os
import re
import shutil
import subprocess
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG_URL = "https://www.curatedtech.au"
MAX_SNAPSHOTS = 4
GIT_BUDGET_BYTES = 800 * 1024 * 1024  # 800 MiB safety ceiling under GitHub's 1 GB recommended limit


def dir_size(path):
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            if os.path.isfile(fp):
                total += os.path.getsize(fp)
    return total


def prune_oldest_backups():
    backups_dir = os.path.join(REPO, "backups")
    if not os.path.isdir(backups_dir):
        return []
    snapshots = sorted(
        d for d in os.listdir(backups_dir)
        if os.path.isdir(os.path.join(backups_dir, d)) and re.match(r"^\d{4}-\d{2}-\d{2}$", d)
    )
    removed = []
    git_bytes = dir_size(os.path.join(REPO, ".git"))
    while snapshots and (len(snapshots) >= MAX_SNAPSHOTS or git_bytes > GIT_BUDGET_BYTES):
        oldest = snapshots.pop(0)
        shutil.rmtree(os.path.join(backups_dir, oldest))
        removed.append(oldest)
        if len(snapshots) < MAX_SNAPSHOTS and git_bytes <= GIT_BUDGET_BYTES:
            break
    return removed


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "CuratedTech-Backup-Bot/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def sanitize_text(s):
    s = re.sub(r"<author>\s*<name>[^<]+</name>", "<author><name>CuratedTech</name>", s)
    s = re.sub(r"[A-Za-z0-9._%+-]+@gmail\.com", "contact@curatedtech.au", s)
    return s


def slugify(text):
    text = re.sub(r"[^a-z0-9]+", "-", text.lower().strip())
    return text.strip("-")[:80] or "untitled"


def get_alt_url(entry):
    for l in entry.get("link", []):
        if l.get("rel") == "alternate" and l.get("type") == "text/html":
            return l.get("href", "")
    return ""


def fetch_all_entries(feed_path):
    entries = []
    start_index = 1
    total = None
    while True:
        url = f"{BLOG_URL}{feed_path}?alt=json&start-index={start_index}&max-results=500"
        data = json.loads(fetch_text(url))["feed"]
        if total is None:
            total = int(data.get("openSearch$totalResults", {}).get("$t", 0))
        batch = data.get("entry", [])
        if not batch:
            break
        entries.extend(batch)
        if len(entries) >= total:
            break
        start_index = len(entries) + 1
    return entries


def write_entries(entries, out_dir, is_post=True):
    os.makedirs(out_dir, exist_ok=True)
    items = []
    seen = set()
    for e in entries:
        title = sanitize_text(e.get("title", {}).get("$t", "Untitled"))
        pub = e.get("published", {}).get("$t", "")
        upd = e.get("updated", {}).get("$t", "")
        url = get_alt_url(e)
        content = sanitize_text(e.get("content", {}).get("$t", ""))
        labels = [c.get("term", "") for c in e.get("category", []) if c.get("term")]
        date_prefix = pub[:10] if len(pub) >= 10 else "unknown-date"
        fname = f"{date_prefix}-{slugify(title)}.md" if is_post else f"{slugify(title)}.md"
        if fname in seen:
            idx = 2
            while f"{fname[:-3]}-{idx}.md" in seen:
                idx += 1
            fname = f"{fname[:-3]}-{idx}.md"
        seen.add(fname)

        fm = [
            "---",
            f'title: "{title.replace(chr(34), chr(92)+chr(34))}"',
            f'published: "{pub}"',
            f'updated: "{upd}"',
            f'url: "{url}"',
        ]
        if is_post:
            labels_yaml = ", ".join(f'"{l.replace(chr(34), chr(92)+chr(34))}"' for l in labels)
            fm.append(f"labels: [{labels_yaml}]")
        fm.append("---\n")
        with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
            f.write("\n".join(fm) + content + "\n")
        items.append((date_prefix, title, url, fname))
    return items


def main():
    removed = prune_oldest_backups()
    posts = fetch_all_entries("/feeds/posts/default")
    pages = fetch_all_entries("/feeds/pages/default")

    posts_dir = os.path.join(REPO, "exports", "posts")
    pages_dir = os.path.join(REPO, "pages")
    theme_dir = os.path.join(REPO, "theme")
    os.makedirs(theme_dir, exist_ok=True)

    post_items = write_entries(posts, posts_dir, is_post=True)
    page_items = write_entries(pages, pages_dir, is_post=False)

    html = sanitize_text(fetch_text(f"{BLOG_URL}/"))
    with open(os.path.join(theme_dir, "curatedtech-homepage.html"), "w", encoding="utf-8") as f:
        f.write(html)
    styles = re.findall(r"<style[^>]*>(.*?)</style>", html, flags=re.DOTALL | re.IGNORECASE)
    css = "\n\n/* --- Next <style> block --- */\n\n".join(s.strip() for s in styles if s.strip())
    with open(os.path.join(theme_dir, "curatedtech-custom-styles.css"), "w", encoding="utf-8") as f:
        f.write("/* Extracted custom & theme CSS from https://www.curatedtech.au/ */\n\n" + css + "\n")

    today = datetime.date.today().isoformat()
    snap_dir = os.path.join(REPO, "backups", today)
    if os.path.exists(snap_dir):
        shutil.rmtree(snap_dir)
    shutil.copytree(os.path.join(REPO, "exports"), os.path.join(snap_dir, "exports"))
    shutil.copytree(pages_dir, os.path.join(snap_dir, "pages"))
    shutil.copytree(theme_dir, os.path.join(snap_dir, "theme"))

    subprocess.run([os.path.join(REPO, "scripts", "audit_backup.sh")], check=True)
    print(json.dumps({
        "posts": len(post_items),
        "pages": len(page_items),
        "snapshot": today,
        "pruned_oldest": removed,
        "git_bytes": dir_size(os.path.join(REPO, ".git")),
        "snapshot_bytes": dir_size(snap_dir),
    }, indent=2))


if __name__ == "__main__":
    main()
