# Research Bridge

[简体中文](README.zh-CN.md) · **[Download 1.1.3 for Obsidian Desktop](https://github.com/BIT-Penry/Research-Bridge/releases/download/1.1.3/Research-Bridge-1.1.3.zip)** · [Release notes and checksums](https://github.com/BIT-Penry/Research-Bridge/releases/tag/1.1.3)

Research Bridge is an Obsidian vault for reading papers, planning experiments and tracking the next thing to test. Start with a paper link, keep notes beside the PDF and follow a task back to the note where you wrote it.

The dashboard and note templates are in Chinese. This guide explains the controls in English.

![Research dashboard with a monochrome F.02 humanoid robot banner, note counts, research collections and an activity heatmap](docs/images/workspace.png)

*These browser previews use the 1.1.0 styles, sample notes and simulated Obsidian APIs. The banner extends a photograph of the Figure 02 humanoid robot using OpenAI image generation.*

## Open the vault

1. Install [Obsidian Desktop](https://obsidian.md/download) 1.15.0 or later. Download **Research-Bridge-1.1.3.zip** above. GitHub's automatic source archives omit the plugin binaries.
2. Extract the ZIP to a new location. In Obsidian choose **Open folder as vault** and select the **Research Bridge** folder containing `科研工作台.md`, `附件` and the hidden `.obsidian` directory.
3. Review the [dashboard script](template/科研工作台.md) and [20 community plugins and the local day/night plugin](THIRD-PARTY.md). Enable community plugins only if you trust them. Open **科研工作台** in Reading view. If you see code, check that Dataview is enabled and **Enable JavaScript Queries** is on.

## Reading in Minimal

Research Bridge Day and Night selects Flexoki at 07:00 and Nord at 19:00 local time. Disable the plugin to choose the theme manually. Run **Toggle reading focus** from the command palette to hide the sidebars temporarily. Click **退出专注** to bring them back.

Notes use a plain background and a maximum width of 75rem. The dashboard keeps a faint dot grid. The file explorer shortens long titles with an ellipsis and keeps only the disclosure arrow on folders. Chinese text uses Songti SC with bold headings and regular body text, falling back to SimSun where needed. English uses Times New Roman and code uses Maple Mono. Fonts are not bundled.

In Reading view and Live Preview, hover over a nested list item to trace its path to the parent items. The colored guides from Blue Topaz disappear when you move the pointer away. Ordered lists use `1.`, `a.`, and `i.` by depth. Bullets change from a solid circle to a hollow circle and then a square. Paper Bridge uses the same markers and hover guides in PDF annotation popovers, the annotation sidebar, and the annotation center. Keep typing numbers in Markdown. To restore the original styling, turn off `research-lists` under Settings → Appearance → CSS snippets.

![The same experiment log in Flexoki and Nord, showing a bold heading, regular body text and a comparison table](docs/images/reading.png)

## Try the sample experiment

Open **知识笔记** (knowledge notes) and select **示例 · 实验为什么需要基线**. Follow its link to the experiment log. The comparison table asks you to change one input while keeping the dataset and random seed fixed.

Back on the dashboard, find **科研任务 → 无日期** (tasks without a due date). Check the task to choose a metric, then open the source note to see the saved checkbox. Search **示例** in **知识画廊** (gallery) to find both examples. You can delete them after the walkthrough.

![Nord task board with an undated task and two example notes in the gallery](docs/images/notes.png)

## Read a paper

- Choose **导入论文链接** and paste an arXiv link, IEEE Xplore link or DOI. Choose **粗读** for a first pass or **精读** for a detailed review. [Paper Bridge](https://github.com/BIT-Penry/Paper-Bridge) fetches metadata and tries to save an accessible PDF and a main figure. Basic import needs network access and no API key.
- In the Paper Bridge PDF reader, select text and press **A** to annotate. Open **资料库 → 论文批注中心** to review annotations across papers. Keep the PDF and its adjacent `*.annotations.md` file together when moving or backing up papers.
- Use **新建实验记录** to record a hypothesis, conditions and results. Write a Markdown task such as `- [ ] Repeat with a second seed` in a note to track it on the dashboard.

## Keep your work safe

[Community plugins](https://help.obsidian.md/plugin-security) and Dataview scripts can read and change files. Optional abstract translation and Copilot require your own provider settings. Check what your provider receives before sending private research. Share the release link with classmates and keep your configured vault private.

For an upgrade, back up your notes, attachments and hidden settings. Open each release in its own folder and migrate changes selectively. Installing a plugin update does not update the dashboard or templates.

## Build from source

With Python 3.9+ and network access, run `python3 scripts/build.py` from the repository root. It checks [template files](vault.lock.json) and [plugin releases](plugins.lock.json) against SHA-256 digests, then writes a ZIP and checksum file to `dist/`. For an offline build, supply `--cache PATH` with verified files under `PATH/<plugin-id>/`.

The dashboard adapts [Haven by InlitX](https://github.com/InlitX/Obsidian-Dashboard-Gallery) and uses [Minimal](https://github.com/kepano/obsidian-minimal). See [component licenses and source links](THIRD-PARTY.md).
