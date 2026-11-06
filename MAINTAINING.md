# 维护说明

这个仓库的 README 是脚本生成的，**不要手改**。改 `data/versions.yaml`，再跑一遍脚本。

## 文件分工

| 路径 | 作用 |
|---|---|
| `data/versions.yaml` | 唯一数据源：版本、平台、版本号、发布日期、备注 |
| `scripts/render.py` | 读清单，生成 `README.md` 与 `README.en.md` |
| `.github/workflows/render-check.yml` | 推送后校验 README 与清单是否一致 |

## 日常改一个版本

```bash
# 1. 改 data/versions.yaml
# 2. 重新生成
python scripts/render.py
# 3. 校验
python scripts/render.py --check
```

依赖只有 pyyaml：

```bash
python -m pip install -r scripts/requirements.txt
```

## 字段说明

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 唯一标识，只在本仓库内使用 |
| `group` | 是 | 对应 `groups` 里定义的 id |
| `name` | 是 | 显示名，一般和仓库名一致 |
| `platform` | 是 | 中文平台名 |
| `platform_en` | 否 | 英文平台名，不填则复用 `platform` |
| `version` | 是 | 与 Release 标签一致，**不要改写格式** |
| `released` | 是 | **Release 发布时间**，不是仓库最后提交时间 |
| `url` | 是 | 必须是 https，指向该分支的 Releases |
| `zh_note` / `en_note` | 是 | 「适合谁」列，一句话 |
| `prerelease` | 否 | `version` / `released` / `zh_label` / `en_label`，填了会在版本号下一行显示 |
| `only_prerelease` | 否 | 只有预发布的仓库，标 `true` 后名字下会加一行「仅预发布」 |

## `released` 为什么要取 Release 时间

仓库最后提交时间（`pushed_at`）和发版时间经常差几周甚至几个月。混用会让「停更」判断完全失真——比如某个分支三个月没发版，但 README 一直有小改动，`pushed_at` 看起来就很新。

取数方式：

```bash
curl -s "https://api.github.com/repos/<owner>/<repo>/releases?per_page=3"
```

看 `published_at` 和 `prerelease` 字段。只有预发布时，用最近一条预发布的时间，并把 `only_prerelease` 标上。

## 状态怎么来的

按 `released` 距 `meta.last_checked` 的天数自动算，不用手写：

| 天数 | 显示 |
|---|---|
| ≤ `active_within_days`（默认 60） | 不显示，视为活跃 |
| ≤ `dormant_after_days`（默认 180） | 「更新较少 · N 天」 |
| > 180 | 「停更 · N 天」 |

## 顶部的「最后核对」行

`meta.last_checked` 改成实际核对的日期。`checked_line_until` 是这一行的保留期限，过期后 `render.py` 会自动不再输出这一行——一个放了一年的「最后核对」比不写更糟。

## 新增一个分支

1. 在 `variants` 里按 `released` 倒序插入
2. 填齐必填字段，`url` 指到 Releases
3. 跑 `python scripts/render.py`
4. 确认中英两份表格都在对应位置多了一行

## 下线一个分支

仓库还在但不该推荐了，把 `zh_note` 改成实话（例如「已停更，仅存档」），状态列会自己变成「停更」。
仓库整个消失的，删掉对应条目，并在 `CHANGELOG.md` 记一笔。
