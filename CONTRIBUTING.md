# 贡献指南 / Contributing

感谢你为 awesome-software 推荐好用的开源软件！分类文件 `lists/*.md` 是唯一需要手动维护的内容，`README.md` 由脚本生成；下载站等资料见 `RESOURCES.md`。

## 快速开始

1. 在 `README.md` 找到最匹配的**分类 / 子分类**，打开对应的 `lists/*.md`
2. 在该子分类表格中新增一行（位置不限）。最少只需填软件链接、Stars 徽章和简介：

```markdown
| [软件名](https://github.com/owner/repo) | ![GitHub Repo stars](https://img.shields.io/github/stars/owner/repo?label=&style=flat) | | | 一句话客观简介。 `平台` `协议` |
```

3. 本地运行 `python scripts/check_lists.py` 检查格式（建议同时运行 `git diff --check`）
4. 提交 Pull Request，标题形如 `Add 软件名` 或 `新增 软件名`

> 版本与发布日期可以留空，每日 CI 会自动补全；不要修改或提交 `README.md`、`LAST_REFRESH.txt`，合并后 CI 会重新生成。

## 条目格式

每个子分类是一张固定五列表格：**软件 / Stars / 版本 / 发布日期 / 简介**。

| 列 | 是否必填 | 说明 |
| --- | --- | --- |
| 软件 | ✅ | 官方名称链接到官方仓库或官网 |
| Stars | GitHub 项目必填 | `![GitHub Repo stars](https://img.shields.io/github/stars/owner/repo?label=&style=flat)`；非 GitHub 项目留空 |
| 版本 / 发布日期 | 可选 | 留空即可，CI 自动补全；如填写须成对出现：`![GitHub Release](https://img.shields.io/github/v/release/owner/repo?label=&style=flat)` 与 `![Date](https://img.shields.io/badge/YYYY--MM--DD-1a7f37)` |
| 简介 | ✅ | 一句话客观描述，以句号（。）结尾，末尾用反引号标注平台与协议，如 `` `跨平台` `MIT` `` |

### 格式细则

- 表头与分隔行固定五列，不要增删列或调换顺序；同一子分类只维护一张表
- 单元格内不要出现 `|`，简介不换行；软件名与简介之间不使用 ` - ` 分隔
- 没有值的单元格留空，不要写 `-`、`无` 或 `N/A`
- 平台标签可写 `Windows`、`macOS`、`Linux`、`跨平台`、`Android`、`Web`、`iOS`，多个标签以空格分隔
- 协议标签写源码许可证（优先 SPDX 标识）；仓库未声明协议或软件为免费闭源 / 专有软件时可省略
- 仓库不含源码、仅提供安装包或成品文件的项目不加协议标签，并在简介末尾加 `无源码` 标签
- 简介只写客观功能，避免「最好用」「神器」「必备」等主观评价
- 无 GitHub Release 的项目，版本与发布日期两列留空，只保留 Stars 徽章
- 非 GitHub 项目（官网、GitLab 等）不使用 GitHub 徽章；失效仓库的 Stars 列写 `![invalid](https://img.shields.io/badge/invalid-lightgrey)`，其余留空

### 示例

```markdown
| [LocalSend](https://github.com/localsend/localsend) | ![GitHub Repo stars](https://img.shields.io/github/stars/localsend/localsend?label=&style=flat) | ![GitHub Release](https://img.shields.io/github/v/release/localsend/localsend?label=&style=flat) | ![Date](https://img.shields.io/badge/2026--11--24-1a7f37) | 局域网内跨设备文件传输工具。 `跨平台` `MIT` |
```

错误写法：用 `- [名字](链接) : 简介` 的列表项、缺少平台/协议标签、使用营销用语。

## 分类标准

分类以**核心功能**为唯一维度：

- **唯一归属**：每款软件只归入一个分类；功能多时按最常用的核心功能判定
- **二级结构**：分类文件标题（`#`）为功能域，子级（`##`）为具体功能；尽量避免只有 1 款软件的子分类，可先并入相近子分类
- **平台作标签**：平台不单独设分类，只写在简介末尾的标签中
- **不设其他 / 杂项**：无法明确归类时归入最相近的功能域
- **分类顺序**：由 `scripts/build_readme.py` 的 `CATEGORIES` 统一维护；新增分类时插入语义相近的位置
- **边界参考**：
  - OCR、翻译、语音识别 / 转写 → `识别与翻译`
  - PDF / 电子书阅读与处理、文件格式转换 → `文档与阅读`
  - 视频 / 流媒体下载（含 m3u8、B 站下载）→ `下载`
  - 桌面壁纸、任务栏美化 → `桌面美化`；窗口管理、音量、亮度、输入法状态 → `窗口与桌面工具`

## 质量要求

- 仅收录**开源**或提供免费版本的软件
- 仅发布安装包或成品、仓库不含源码的免费项目可以收录，但必须在简介末尾标注 `无源码`
- 优先收录仍在维护、star 数较高的项目
- 不收录已归档（archived）、长期无更新或含明显广告 / 流氓行为的软件
- 不重复收录已有条目（提交前请先搜索 `lists/`）

## 仓库结构

```
awesome-software/
├── lists/                # 手动维护的软件条目（分类文件）
├── README.md             # 自动生成的无徽章索引
├── scripts/              # 校验、日期刷新、排序与 README 生成脚本
├── CONTRIBUTING.md       # 本贡献指南
├── LICENSE               # 清单本身的许可（CC0）
└── RESOURCES.md          # 下载站、镜像站与资料合集
```

## 许可

本清单（`README.md`、`lists/*.md` 及整理成果）以 **CC0 1.0** 发布，可自由复制与再分发；所收录的各款软件仍归其原作者所有，请遵守各自的许可证。

感谢你的贡献！🎉
