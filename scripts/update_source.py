#!/usr/bin/env python3
"""Cập nhật apps.json (AltStore source) từ GitHub Releases của itzzace/ytkace.

- Đọc các bản phát hành mới nhất qua GitHub API.
- Với mỗi file .ipa chưa có trong apps.json: tải về, đọc phiên bản YouTube,
  iOS tối thiểu, tính size + sha256, rồi thêm vào danh sách versions.
- Cập nhật appPermissions (entitlements + privacy) theo IPA mới nhất.
- Chỉ ghi file khi có thay đổi.
"""
import hashlib
import json
import os
import plistlib
import re
import struct
import sys
import tempfile
import urllib.request
import zipfile

UPSTREAM = os.environ.get("UPSTREAM_REPO", "itzzace/ytkace")
SOURCE_FILE = os.environ.get("SOURCE_FILE", "apps.json")
BUNDLE_ID = "com.google.ios.youtube"
RELEASES_TO_SCAN = int(os.environ.get("RELEASES_TO_SCAN", "3"))
MAX_VERSIONS = int(os.environ.get("MAX_VERSIONS", "10"))
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def http_get(url, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "ytkace-altstore"})
    if TOKEN and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    return urllib.request.urlopen(req, timeout=120)


def get_releases():
    with http_get(f"https://api.github.com/repos/{UPSTREAM}/releases?per_page={RELEASES_TO_SCAN}") as r:
        releases = json.load(r)
    return [r for r in releases if not r.get("draft")]


def download(url, path):
    sha = hashlib.sha256()
    size = 0
    with http_get(url, accept="application/octet-stream") as r, open(path, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
            sha.update(chunk)
            size += len(chunk)
    return size, sha.hexdigest()


def read_ipa(path):
    with zipfile.ZipFile(path) as z:
        plist_name = next(n for n in z.namelist() if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", n))
        info = plistlib.loads(z.read(plist_name))
        exe = z.read(plist_name.rsplit("/", 1)[0] + "/" + info["CFBundleExecutable"])

    entitlements = []
    i = exe.find(b"\xfa\xde\x71\x71")  # magic của entitlements blob
    if i != -1:
        length = struct.unpack(">I", exe[i + 4:i + 8])[0]
        try:
            entitlements = sorted(plistlib.loads(exe[i + 8:i + length]))
        except Exception:
            pass

    privacy = {
        k: str(v) for k, v in info.items()
        if k.startswith("NS") and k.endswith("UsageDescription")
    }
    return {
        "bundle": info.get("CFBundleIdentifier"),
        "version": info.get("CFBundleShortVersionString"),
        "build": info.get("CFBundleVersion"),
        "min_os": info.get("MinimumOSVersion"),
        "entitlements": entitlements,
        "privacy": privacy,
    }


def os_key(v):
    return tuple(int(x) for x in re.findall(r"\d+", v or "0"))


def clean_notes(body, limit=1500):
    text = re.sub(r"\r", "", body or "").strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def main():
    with open(SOURCE_FILE, encoding="utf-8") as f:
        source = json.load(f)
    app = next(a for a in source["apps"] if a["bundleIdentifier"] == BUNDLE_ID)
    versions = app.setdefault("versions", [])
    known = {v["downloadURL"] for v in versions}

    newest_meta = None
    added = 0
    for rel in get_releases():
        tag = rel["tag_name"].lstrip("v")
        date = rel["published_at"][:10]
        for asset in rel.get("assets", []):
            if not asset["name"].endswith(".ipa"):
                continue
            url = asset["browser_download_url"]
            if url in known:
                continue
            print(f"Tải {asset['name']} …", flush=True)
            with tempfile.TemporaryDirectory() as tmp:
                path = os.path.join(tmp, "app.ipa")
                size, sha = download(url, path)
                meta = read_ipa(path)
            if meta["bundle"] != BUNDLE_ID:
                print(f"  Bỏ qua: bundle id là {meta['bundle']}")
                continue
            versions.append({
                "version": meta["version"],
                "buildVersion": meta["build"],
                "marketingVersion": f"{tag} (YouTube {meta['version']})",
                "date": date,
                "localizedDescription": clean_notes(rel.get("body"))
                    or f"YTKACE {tag} trên YouTube {meta['version']}.",
                "downloadURL": url,
                "size": size,
                "sha256": sha,
                "minOSVersion": meta["min_os"],
            })
            known.add(url)
            added += 1
            if newest_meta is None:
                newest_meta = meta
            print(f"  Đã thêm: YouTube {meta['version']}, iOS {meta['min_os']}+, {size} byte")

    if not added:
        print("Không có bản mới.")
        return 0

    # Mới nhất lên đầu; cùng ngày thì bản cần iOS cao hơn đứng trước.
    versions.sort(key=lambda v: (v.get("date", ""), os_key(v.get("minOSVersion"))), reverse=True)
    # AltStore nhận diện phiên bản theo version + buildVersion (của YouTube),
    # nên chỉ giữ bản YTKACE mới nhất cho mỗi phiên bản YouTube.
    seen = set()
    versions[:] = [v for v in versions
                   if (k := (v["version"], v.get("buildVersion"))) not in seen and not seen.add(k)]
    del versions[MAX_VERSIONS:]

    if newest_meta:
        perms = app.setdefault("appPermissions", {})
        perms["entitlements"] = newest_meta["entitlements"]
        old_privacy = perms.get("privacy", {})
        perms["privacy"] = {k: old_privacy.get(k, v) for k, v in newest_meta["privacy"].items()}

    with open(SOURCE_FILE, "w", encoding="utf-8") as f:
        json.dump(source, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Đã cập nhật {SOURCE_FILE}: thêm {added} bản.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
