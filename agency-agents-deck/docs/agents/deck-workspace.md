# Deck Workspace

工作区：`agency-agents/agency-agents-deck/`

## 命令

```bash
deckkit check     # 确定性检查
deckkit build     # 生成 dist/<name>.pptx
FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf deckkit render
                  # 生成 dist/<name>.pdf 与 dist/png/slide-*.png（本机必须带 FONTCONFIG_FILE，否则 LibreOffice 找不到 CJK 字体并回退成方块）
python3 scripts/verify_notes.py
                  # 逐页比对 slide notes 与 dist/<name>.pptx 的 notesSlide 文本，检查 notes: | 与 claim 截断
```

工具链：`deckkit 0.1.0`、Python 依赖（`python-pptx`、`PyYAML`、`Pillow`）、`soffice`、`pdftoppm` 均已验证可用。

## 状态文件

- `BRIEF.md` — 受众、场合、目标、throughline、约束（`/grill-with-brief` 维护）
- `GLOSSARY.md` — 术语与统一措辞（`/narrative-modeling` 维护）
- `DESIGN.md` — 视觉约定
- `theme.yaml` — 生效的设计 token（字体：Noto Sans CJK SC，经 `FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf deckkit render` 验证可用）
- `deck.yaml` — deck 元数据与检查配置
- `slides/` — 幻灯片源文件；格式权威来源为 `/claim-first` 拥有的 `SLIDE-FORMAT.md`
- `.scratch/<slug>/` — 临时调研笔记
- `docs/adr/` — 难逆转的叙事与格式决策

## 字体与渲染

- 字体：`Noto Sans CJK SC`（`~/Library/Fonts/NotoSansCJKsc-*.otf`；LibreOffice 仅在设置 `FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf` 时可发现 CJK 字体；`PingFang SC` 在 AssetsV2 中 LibreOffice 扫不到）
- 渲染坑：`deckkit render` 不删除已有 PDF；修改字体/主题后先删 `dist/<name>.pdf` 再 render，否则读到的可能是旧 PDF
- 预览依赖 LibreOffice（`soffice`）与 poppler（`pdftoppm`），均已安装
