#!/usr/bin/env python3
"""GitHub 仓库中文速览

输入一个 GitHub 仓库链接（或 用户名/仓库名），用中文打印这个项目是干什么的：
简介、星标数、主要语言、许可证、最近更新时间等。

只用 Python 标准库，不需要安装任何东西，也不需要 API Key。
用法：
    python3 explain.py https://github.com/harry0703/MoneyPrinterTurbo
    python3 explain.py harry0703/MoneyPrinterTurbo
"""

import json
import sys
import urllib.error
import urllib.request


def parse_repo(text):
    """把链接或 用户名/仓库名 解析成 (用户名, 仓库名)。"""
    text = text.strip().rstrip("/")
    if text.endswith(".git"):
        text = text[:-4]
    if "github.com/" in text:
        text = text.split("github.com/", 1)[1]
    parts = [p for p in text.split("/") if p]
    if len(parts) < 2:
        return None
    return parts[0], parts[1]


def fetch_repo(owner, repo):
    url = f"https://api.github.com/repos/{owner}/{repo}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-repo-explainer-zh",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def main():
    if len(sys.argv) < 2:
        print("用法: python3 explain.py <GitHub仓库链接 或 用户名/仓库名>")
        print("例子: python3 explain.py harry0703/MoneyPrinterTurbo")
        return 1

    parsed = parse_repo(sys.argv[1])
    if not parsed:
        print("没看懂这个输入，请给仓库链接或 用户名/仓库名")
        return 1
    owner, repo = parsed

    try:
        data = fetch_repo(owner, repo)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"找不到仓库 {owner}/{repo}，检查一下名字有没有打错")
        elif e.code == 403:
            print("GitHub 接口限流了（没登录每小时 60 次），过一会儿再试")
        else:
            print(f"请求失败，状态码 {e.code}")
        return 1
    except urllib.error.URLError:
        print("连不上 GitHub，检查一下网络")
        return 1

    license_name = (data.get("license") or {}).get("name") or "未标注"
    print(f"项目：{data['full_name']}")
    print(f"简介：{data.get('description') or '（作者没写简介）'}")
    print(f"星标：{data['stargazers_count']}  收藏分叉：{data['forks_count']}")
    print(f"主要语言：{data.get('language') or '未标注'}")
    print(f"许可证：{license_name}")
    print(f"最近更新：{data['updated_at'][:10]}")
    if data.get("homepage"):
        print(f"项目主页：{data['homepage']}")
    print(f"仓库链接：{data['html_url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
