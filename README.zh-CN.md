# Research Bridge · 科研工作台

[English](README.md) · **[下载 1.1.3 完整包](https://github.com/BIT-Penry/Research-Bridge/releases/download/1.1.3/Research-Bridge-1.1.3.zip)** · [版本说明与校验文件](https://github.com/BIT-Penry/Research-Bridge/releases/tag/1.1.3)

读论文时想到一个值得验证的细节，可以直接在笔记里写下待办。下次打开科研工作台，点任务就能回到当时的笔记，接着设计实验。论文、批注、实验记录和任务都保存在自己的 Obsidian 仓库里。

![黑白 F.02 人形机器人横幅下的科研工作台，包含研究集合、笔记统计与年度热力图](docs/images/workspace.png)

*本页配图均为浏览器预览，使用 1.1.0 的主题样式、示例笔记和模拟的 Obsidian 接口。黑白横幅由 OpenAI 图像工具基于 Figure 02 人形机器人照片扩展而成。*

## 第一次打开

1. 安装 [Obsidian 桌面版](https://obsidian.md/download) 1.15.0 或更高版本。下载上方的 **Research-Bridge-1.1.3.zip**。GitHub 自动生成的 Source code 包不含插件运行文件。
2. 解压到新目录。在 Obsidian 选择「打开文件夹作为仓库」，选中 **Research Bridge** 文件夹。这一层应有 `科研工作台.md`、`附件` 和隐藏的 `.obsidian` 文件夹。
3. 先了解[工作台脚本](template/科研工作台.md)和[随包提供的 20 个社区插件和 1 个本地插件](THIRD-PARTY.md)，确认信任后再启用第三方插件。打开「科研工作台」并切到阅读视图。如果只看到代码，请确认 Dataview 和它的 **Enable JavaScript Queries** 均已开启。

## 在 Minimal 中阅读

Research Bridge Day and Night 按本地时间在 07:00 切换至 Flexoki 暖白墨青，19:00 切换至 Nord 蓝灰夜读。关闭该插件即可自行选择配色。在命令面板搜索「切换专注阅读」可暂时收起侧栏，点击「退出专注」即可恢复。

笔记采用纯色背景，页宽上限为 75rem。工作台保留淡点阵。文件树中的长标题以省略号收尾，文件夹只保留展开箭头。中文优先使用宋体-简（Songti SC），缺少时回退到 SimSun 等字体。标题加粗，普通正文保持常规字重。英文使用 Times New Roman，代码使用 Maple Mono。安装包不含字体。

在阅读模式和实时预览中，将鼠标移到嵌套列表的子项上，Blue Topaz 的彩色连线会标出它到上级的路径。移开鼠标，连线就会消失。有序列表按层级显示为 `1.`、`a.`、`i.`，无序列表依次使用实心圆、空心圆和小方块。Paper Bridge 的 PDF 批注弹窗、右侧批注栏和批注中心也使用相同的分级符号和悬停连线。按常规 Markdown 语法输入数字即可。要恢复原样，在「设置 → 外观 → CSS 代码片段」关闭 `research-lists`。

![同一篇实验记录在 Flexoki 暖白和 Nord 蓝灰配色中的标题、正文和表格对照](docs/images/reading.png)

## 用两篇示例走一遍

打开「知识笔记」里的「示例 · 实验为什么需要基线」，沿着链接进入「示例 · 两种方法的对照实验」。表格里已经列出了数据和随机种子等需要固定的条件，留给你填入要比较的改动和测量结果。

回到「科研任务 → 无日期」，勾选「为下一次对照实验选一个评价指标」，再打开来源笔记，就能看到同步后的复选框。在知识画廊搜「示例」可以找回这两篇笔记，熟悉后可自行删除。

![Nord 夜间模式下的科研任务与知识画廊，显示一条无日期任务和两篇示例笔记](docs/images/notes.png)

## 导入自己的第一篇论文

- 在首页点「导入论文链接」，粘贴 arXiv、IEEE Xplore 链接或 DOI，再选粗读或精读。[Paper Bridge](https://github.com/BIT-Penry/Paper-Bridge) 会获取论文信息，并尝试保存可访问的 PDF 和方法主图。基础导入需要联网，无需 API 密钥。
- 在 Paper Bridge 阅读器中选中文字，按 **A** 写批注。在「资料库 → 论文批注中心」按类别、标签或原文顺序回顾。备份或移动时请把 PDF 和同目录的 `*.annotations.md` 一起保留。
- 点「新建实验记录」，写下假设、条件和结果。在笔记里添加 `- [ ] 换一个随机种子复测`，就能在任务看板跟进。

## 分享和更新

[第三方插件](https://help.obsidian.md/plugin-security)和 Dataview 脚本可以读写文件。摘要翻译和 Copilot 按需配置自己的服务，使用前请确认哪些内容会发送给服务商。分享时把下载链接发给同学，保管好已经填入密钥和研究资料的个人仓库。

升级前请备份笔记、附件和隐藏的 `.obsidian` 配置。新版本解压到单独目录，按需迁移改动，避免整包覆盖。更新插件不会同步工作台和模板。

## 从源码打包

使用 Python 3.9 或更高版本，在仓库根目录运行 `python3 scripts/build.py`。脚本会下载指定版本的插件，按[模板清单](vault.lock.json)和[插件清单](plugins.lock.json)核对 SHA-256，在 `dist/` 生成 ZIP 和校验文件。离线构建可加 `--cache 路径`，将已验证的插件文件按插件 ID 分目录存放。

工作台基于 [InlitX 的 Haven](https://github.com/InlitX/Obsidian-Dashboard-Gallery) 改编，使用 [Minimal 主题](https://github.com/kepano/obsidian-minimal)。各组件的授权和源码见[第三方声明](THIRD-PARTY.md)。
