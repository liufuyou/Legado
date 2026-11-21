#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/versions.yaml 生成 README.md 与 README.en.md。

改版本只动 data/versions.yaml。README 是产物，手改会在下次生成时被覆盖。

用法:
    python scripts/render.py           生成
    python scripts/render.py --check   只校验是否与清单一致

约定:
    - version 照抄 Release 标签，不要自己改格式，渲染时才统一去掉前导 v
    - released 填 Release 发布时间，不是仓库最后提交时间
    - group 必须是 groups 里定义过的 id，章节顺序就是 groups 的顺序
    - variants 的书写顺序就是表格行序，不自动排序
    - 推上去之后 CI 会跑 --check，手改 README 会直接失败
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit(
        "缺少依赖 pyyaml。请先运行：\n"
        "    python -m pip install -r scripts/requirements.txt"
    )

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "versions.yaml"
REPO = "liufuyou/Legado"

TITLE = {
    "zh": "阅读（Legado）第三方版本",
    "en": "Legado third-party builds",
}
TAGLINE = {
    "zh": "官方仓库清空后，还在更新的第三方分支都在这。",
    "en": "Third-party forks that still ship releases after the official repo was emptied.",
}
STAR_CTA = {
    "zh": "⭐️star 支持，感谢！",
    "en": "⭐️ star for support, thank you!",
}

STATUS_LABEL = {
    "active": ("活跃", "Active"),
    "low": ("更新较少", "Less active"),
    "dormant": ("停更", "Dormant"),
}


def parse_date(value) -> date | None:
    if not value:
        return None
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value))


def status_of(released: date | None, anchor: date, active_days: int, dormant_days: int) -> str:
    if released is None:
        return "dormant"
    age = (anchor - released).days
    if age <= active_days:
        return "active"
    if age <= dormant_days:
        return "low"
    return "dormant"


def cell(text) -> str:
    if text is None or text == "":
        return "—"
    return str(text).replace("|", "\\|")


def sorted_variants(data: dict) -> list[dict]:
    return sorted(
        data["variants"],
        key=lambda v: parse_date(v.get("released")) or date.min,
        reverse=True,
    )


def star_para(lang: str) -> str:
    """求星入口。GitHub 没有能直接完成 star 的 GET 地址，这里只负责把人送到 Star 按钮所在的页面。"""
    return f'<p align="center"><a href="https://github.com/{REPO}">{STAR_CTA[lang]}</a></p>'


def build_table(data: dict, lang: str) -> list[str]:
    meta = data["meta"]
    anchor = parse_date(meta["last_checked"])
    active_days = int(meta.get("active_within_days", 60))
    dormant_days = int(meta.get("dormant_after_days", 180))

    head = {
        "zh": "| 版本 | 平台 | 最新版本 | 最近更新 | 适合谁 |",
        "en": "| Build | Platform | Latest | Released | Who it suits |",
    }[lang]
    lines = [head, "|---|---|---|---|---|"]

    for v in sorted_variants(data):
        released = parse_date(v.get("released"))
        status = status_of(released, anchor, active_days, dormant_days)
        age = (anchor - released).days if released else None

        name = f"[{v['name']}]({v['url']})"
        if v.get("only_prerelease"):
            mark = "仅预发布" if lang == "zh" else "pre-release only"
            name = f"{name}<br><sub>{mark}</sub>"

        ver = cell(v.get("version"))
        pre = v.get("prerelease") or {}
        if pre.get("version"):
            label = pre.get("zh_label") if lang == "zh" else pre.get("en_label")
            label = label or ("预发布" if lang == "zh" else "pre-release")
            ver = f"{ver}<br><sub>{label} {pre['version']}</sub>"

        updated = released.isoformat() if released else "—"
        if status != "active" and age is not None:
            word = STATUS_LABEL[status][0 if lang == "zh" else 1]
            unit = " 天" if lang == "zh" else " d"
            updated = f"{updated}<br><sub>{word} · {age}{unit}</sub>"

        note = v.get("zh_note") if lang == "zh" else v.get("en_note")
        platform = v.get("platform")
        if lang == "en" and v.get("platform_en"):
            platform = v["platform_en"]
        lines.append(f"| {name} | {cell(platform)} | {ver} | {updated} | {cell(note)} |")
    return lines


def build_zh(data: dict) -> list[str]:
    meta = data["meta"]
    anchor = parse_date(meta["last_checked"])
    active_days = int(meta.get("active_within_days", 60))
    dormant_days = int(meta.get("dormant_after_days", 180))
    variants = sorted_variants(data)
    active = sum(
        1
        for v in variants
        if status_of(parse_date(v.get("released")), anchor, active_days, dormant_days) == "active"
    )

    out = [
        f"# {TITLE['zh']}",
        "",
        f"<p align=\"center\">{TAGLINE['zh']}</p>",
        "",
        star_para("zh"),
        "",
    ]
    if not (meta.get("checked_line_until") and anchor > parse_date(meta["checked_line_until"])):
        out.append(f"**最后核对 {anchor.isoformat()}** ｜ {len(variants)} 个版本，{active} 个近 {active_days} 天内有更新")
        out.append("")
    out += [
        "**目录**：[为什么有这份清单](#为什么有这份清单) · [版本对照](#版本对照) · "
        "[MD3 怎么选包](#md3-怎么选包) · [装之前要知道的三件事](#装之前要知道的三件事) · "
        "[换版本与迁移](#换版本与迁移) · [常见问题](#常见问题) · [免责声明](#免责声明)",
        "",
        "## 为什么有这份清单",
        "",
        "原仓库 `gedoor/legado` 已在 2026 年清空：代码、发行版、标签全删，只留一份公告。"
        "作者称项目涉及侵权、已承担相应法律责任，并劝停止传播。",
        "",
        "官方停更之后，接手的是社区分支。这份清单只做一件事：把还在发版的列出来，"
        "说清楚每个是给谁用的。",
        "",
        "本页不提供安装包，只指向各分支自己的 Releases。",
        "",
        "## 版本对照",
        "",
        "按最近一次发版倒序。**「最近更新」取的是 Release 发布时间，不是仓库最后提交时间**——"
        "这两个常常差几周，混着看会误判某个版本已经死了。",
        "",
        *build_table(data, "zh"),
        "",
        "## MD3 怎么选包",
        "",
        "只有 legado-with-MD3 分多个包，其余分支一般一个通用包。",
        "",
        "| 包 | 区别 |",
        "|---|---|",
        "| `core` | 基础包，云端 OCR 能用，体积小 |",
        "| `comic` | 内置本地 OCR 和擦字，体积大不少，看漫画选它 |",
        "",
        "架构基本都拿 `arm64-v8a`，只有 2017 年前的老机器才需要考虑 32 位包。",
        "",
        "## 装之前要知道的三件事",
        "",
        "1. **多数分支沿用 `io.legado.app` 这个包名**，签名不同，覆盖安装会失败，只能先卸载。"
        "书源、书架、阅读进度会一起没——换之前先在旧版里导出备份。",
        "2. **MD3 是例外**，包名是 `io.legato.kazusa`，可以和原版并存。"
        "装上去用几天不合适就删，原版数据一点没动。想稳妥试，走这条。",
        "3. **没法验证包和源码是不是一回事。** 这些仓库都开源，但你装的那个 APK 是不是它编出来的，"
        "除非自己编译，否则无从核对。所以只从上面这些 Releases 拿，别用来路不明的网盘包。",
        "",
        "## 换版本与迁移",
        "",
        "- 旧版里先导出：书源、书架、阅读记录是分开备份的，别只导一样。",
        "- 包名相同的两个版本不能共存，装新的就得卸旧的。卸之前确认备份文件在手机上、能打开。",
        "- 导回去的时候先导书源、再导书架，阅读进度跟着书架走，顺序反了进度会找不到书。",
        "- 不同分支的数据库结构未必一致，跨分支导入可能只剩书名，章节和进度对不上。",
        "",
        "## 常见问题",
        "",
        "**装完打不开、闪退。** 先确认卸干净了，同包名的旧版残留会导致签名校验失败。"
        "还不行就换一个分支，这些包的稳定性差别比想象中大。",
        "",
        "**书源导进去搜不到书。** 多半是单个源失效，不是 App 的问题。"
        "批量更新后失败率高，就把报错的那几个禁掉。",
        "",
        "**电脑上怎么用。** 只有 Legado-Tauri，而且至今只有预发布，功能不全，当补充用。",
        "",
        "**和旧版数据互通吗。** 同包名的分支之间通常能直接覆盖，不同包名（比如 MD3）得走导出导入。",
        "",
        "## 免责声明",
        "",
        "- 本页只整理公开链接，不托管、不分发任何安装包。",
        "- 各版本版权归各自作者，本项目与它们没有隶属关系。",
        "- 安装包的安全性、可用性由使用者自行判断，本页不作背书。",
        "- 请遵守所在地法律法规，仅供个人学习使用。",
        "",
        "维护与变更：[变更记录](./CHANGELOG.md) · [贡献说明](./CONTRIBUTING.md)",
        "",
    ]
    return out


def build_en(data: dict) -> list[str]:
    meta = data["meta"]
    anchor = parse_date(meta["last_checked"])
    active_days = int(meta.get("active_within_days", 60))
    dormant_days = int(meta.get("dormant_after_days", 180))
    variants = sorted_variants(data)
    active = sum(
        1
        for v in variants
        if status_of(parse_date(v.get("released")), anchor, active_days, dormant_days) == "active"
    )

    out = [
        f"# {TITLE['en']}",
        "",
        f"<p align=\"center\">{TAGLINE['en']}</p>",
        "",
        star_para("en"),
        "",
    ]
    if not (meta.get("checked_line_until") and anchor > parse_date(meta["checked_line_until"])):
        out.append(f"**Last checked {anchor.isoformat()}** ｜ {len(variants)} builds, {active} updated within {active_days} days")
        out.append("")
    out += [
        "**Contents**: [Why this list](#why-this-list) · [Builds](#builds) · "
        "[Which MD3 package](#which-md3-package) · [Before you install](#before-you-install) · "
        "[Switching and migrating](#switching-and-migrating) · [FAQ](#faq) · [Disclaimer](#disclaimer)",
        "",
        "## Why this list",
        "",
        "The original repo `gedoor/legado` was emptied in 2026: code, releases and tags all deleted, "
        "leaving only a notice. The author said the project involved infringement, accepted legal "
        "responsibility, and asked people to stop distributing it.",
        "",
        "Since then, community forks have kept shipping. This list does one thing: show which ones "
        "still release, and who each one is for.",
        "",
        "No installers are hosted here — every link goes to that fork's own Releases page.",
        "",
        "## Builds",
        "",
        "Newest release first. **\"Released\" is the release date, not the last commit date** — the two "
        "often differ by weeks, and mixing them up makes a live fork look abandoned.",
        "",
        *build_table(data, "en"),
        "",
        "## Which MD3 package",
        "",
        "Only legado-with-MD3 ships several packages; the others generally ship one universal build.",
        "",
        "| Package | Difference |",
        "|---|---|",
        "| `core` | Base build, cloud OCR works, smaller download |",
        "| `comic` | Bundled local OCR and watermark removal, much larger — pick this for manga |",
        "",
        "Take `arm64-v8a` unless the device is very old; 32-bit builds are only needed on pre-2017 hardware.",
        "",
        "## Before you install",
        "",
        "1. **Most forks reuse the package name `io.legado.app`** but are signed differently, so "
        "installing over the original fails — you must uninstall first. Sources, bookshelf and reading "
        "progress go with it, so export a backup from the old build before switching.",
        "2. **MD3 is the exception**, with the package name `io.legato.kazusa`. It installs alongside the "
        "original, so you can try it and delete it later without touching your data.",
        "3. **You cannot verify that the APK matches the source.** These repos are open, but whether the "
        "binary you install was built from them is unverifiable unless you compile it yourself. Take "
        "builds from the Releases pages above, not from random file-sharing links.",
        "",
        "## Switching and migrating",
        "",
        "- Export from the old build first: sources, bookshelf and reading history are backed up separately.",
        "- Two builds with the same package name cannot coexist; confirm the backup file opens before uninstalling.",
        "- Import sources first, then the bookshelf — progress travels with the bookshelf, and the reverse order loses it.",
        "- Databases differ between forks. Cross-fork imports may keep only titles, losing chapters and progress.",
        "",
        "## FAQ",
        "",
        "**It crashes on launch.** Make sure the old build was fully removed — leftovers under the same "
        "package name break signature checks. Otherwise try another fork; stability varies a lot.",
        "",
        "**Sources import but search finds nothing.** Usually one dead source, not the app. Disable the "
        "ones that error out after a bulk update.",
        "",
        "**Desktop?** Only Legado-Tauri, and it is pre-release only, so treat it as a supplement.",
        "",
        "**Will my old data carry over?** Between forks sharing a package name, usually yes. Across "
        "different package names (MD3, for example) you have to export and import.",
        "",
        "## Disclaimer",
        "",
        "- This page only indexes public links. No installers are hosted or distributed here.",
        "- Each build belongs to its own author; this project is not affiliated with any of them.",
        "- Safety and usability of each build are for the user to judge; no endorsement is implied.",
        "- Follow the laws of your jurisdiction. For personal study only.",
        "",
        "Maintenance: [Changelog](./CHANGELOG.md) · [Contributing](./CONTRIBUTING.md)",
        "",
    ]
    return out


def validate(data: dict) -> None:
    problems: list[str] = []
    groups = {g["id"] for g in data.get("groups", [])}
    seen: set[str] = set()
    required = ("id", "group", "name", "platform", "version", "released", "url")
    for v in data.get("variants", []):
        missing = [k for k in required if not v.get(k)]
        if missing:
            problems.append(f"{v.get('id', '?')}: 缺字段 {', '.join(missing)}")
        if v.get("id") in seen:
            problems.append(f"{v['id']}: id 重复")
        seen.add(v.get("id"))
        if v.get("group") not in groups:
            problems.append(f"{v.get('id')}: 分组 {v.get('group')} 未在 groups 中定义")
        if not str(v.get("url", "")).startswith("https://"):
            problems.append(f"{v.get('id')}: url 必须是 https")
        try:
            parse_date(v.get("released"))
        except ValueError:
            problems.append(f"{v.get('id')}: released 不是 YYYY-MM-DD 格式")
    if problems:
        print("清单有问题：")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)


def main(argv: list[str]) -> int:
    if not DATA.exists():
        sys.exit(f"找不到数据文件：{DATA}")

    check_only = "--check" in argv
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    validate(data)

    stale: list[str] = []
    for lang, filename in (("zh", "README.md"), ("en", "README.en.md")):
        path = ROOT / filename
        content = "\n".join(build_zh(data) if lang == "zh" else build_en(data))
        if not content.endswith("\n"):
            content += "\n"
        if check_only:
            current = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else ""
            if current != content:
                stale.append(filename)
            continue
        # 不指定会在 Windows 上写出 CRLF
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"已生成 {filename}")

    if check_only:
        if stale:
            print(f"{'、'.join(stale)} 与 data/versions.yaml 不一致，请运行 python scripts/render.py 重新生成。")
            return 1
        print("README 与清单一致。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
