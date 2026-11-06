# 贡献说明

欢迎指出错误，尤其是这三类：

- **版本号或日期不对**：哪个分支发了新版，表格里还是旧的
- **分支已停更或仓库消失**：链接打不开，或者几个月没动静
- **描述不准**：比如某个分支其实不支持某平台

## 怎么提

开 issue 就行。带上这几样，能省一轮确认：

1. 哪个条目（写名字）
2. 应该改成什么
3. 依据的链接（Release 页面、仓库地址，或截图）

如果你更习惯直接改：

```bash
git clone https://github.com/liufuyou/legado-builds.git
cd legado-builds
python -m pip install -r scripts/requirements.txt
# 改 data/versions.yaml
python scripts/render.py
git commit -am "更新 xxx 到 3.xx.xx"
```

**只改 `data/versions.yaml`，不要改 README。** README 由脚本生成，手改的部分会被下一次渲染覆盖，CI 也会拦下来。

## 不接受什么

- 来路不明的安装包、网盘链接
- 要求把某个分支的 APK 传到本仓库
- 推广性质的源或站点

本仓库只做索引，不托管任何文件。
