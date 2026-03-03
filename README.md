# RNSinger GitHub Pages Demo

本目录用于部署论文音频对比页面。

## 文件说明

- `index.html`: Demo 页面
- `audio_manifest.json`: 音频清单（页面读取此文件构建表格）
- `generate_manifest.py`: 从 `wavs/` 与 `posterior_wavs/` 自动生成清单

## 使用方式

1. 当你新增/替换音频后，在本目录执行：

   ```bash
   python3 generate_manifest.py
   ```

2. 本地预览（推荐，避免浏览器直接打开 HTML 的跨域限制）：

   ```bash
   python3 -m http.server 8000
   ```

   然后访问：`http://localhost:8000`

3. 部署到 GitHub Pages：
   - 直接将 `web_pages` 作为发布目录，或
   - 将本目录内容推送到独立仓库分支（如 `gh-pages`）。
