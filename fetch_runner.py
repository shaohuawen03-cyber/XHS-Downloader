"""One-shot fetch runner for GitHub Actions: download one Xiaohongshu work via XHS-Downloader.
Reads FETCH_URL (required) and XHS_COOKIE (optional) from env. Writes result.json next to downloads.
"""
import asyncio
import json
import os
import sys

from source import XHS


async def main() -> int:
    url = os.environ.get("FETCH_URL", "").strip()
    if not url:
        print("FETCH_URL is empty")
        return 2
    cookie = os.environ.get("XHS_COOKIE", "").strip()
    async with XHS(
        work_path=".",
        folder_name="Download",
        cookie=cookie,
        image_format="AUTO",
        download_record=False,
        author_archive=False,
        folder_mode=True,
        timeout=15,
        max_retry=3,
        avg_delay=2.0,
        language="zh_CN",
    ) as xhs:
        result = await xhs.extract(url, download=True)
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, default=str)
    print(json.dumps(result, ensure_ascii=False, default=str)[:2000])
    return 0 if result else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
