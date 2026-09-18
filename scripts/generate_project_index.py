# -*- coding: utf-8 -*-
"""
项目文件总目录生成器

用途：扫描仓库根目录（及若干关键子目录），按预设规则把文件归入分类，
生成 项目文件总目录.md（主索引，git友好）和 项目文件总目录.html（可浏览版）。

设计原则：
- 索引本身不手工维护内容，只做"文件存在性+归类"的自动盘点，避免与实际文件状态脱节。
- 需要人工判断的内容（如"文外文献"内部子分类、版本关系说明）不在这里生成，
  留在各自的规范/说明文档里（如 2072_文外文献分类目录_v1.md），本索引只负责指向它们。
- 新文件加进来不需要改这个脚本也能被看到——未匹配任何规则的文件进"未分类"桶，
  提示需要给它加一条分类规则或人工归档，而不是被静默忽略。

用法：在仓库根目录运行 `python scripts/generate_project_index.py`
"""

import os
import re
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 顶层规则：按文件名正则匹配分类。越靠前优先级越高。
RULES = [
    (r'^2072_v\d+\.md$', '正文基准版本'),
    (r'^2072_决策日志.*\.md$', '决策与工作文件'),
    (r'^2072_重整工作文件.*\.md$', '决策与工作文件'),
    (r'^2072_英文版_正文层.*\.md$', '英文版工程'),
    (r'^2072_英文.*\.md$', '英文版工程'),
    (r'技术规格.*\.md$', '技术规格附件'),
    (r'^2072_反对文集.*\.md$', '反对文集（N-2，世界外批评）'),
    (r'^2072_文内文献.*\.md$', '文内文献规范（N-3，世界内虚构文本）'),
    (r'^2072_文外文献.*\.md$', '文外文献（现实世界参考文献）'),
    (r'^(人的社会与社会的人|正当性的举证方向|The-Burden-of-Justification)\.md$', '文外文献（现实世界参考文献）'),
    (r'^Road to Serfdom\.png$', '文外文献（现实世界参考文献）'),
    (r'^2072_中观世界文档.*\.docx$', '辅助创作材料'),
    (r'^2072_故事素材.*\.md$', '辅助创作材料'),
    (r'^如果我在2072.*\.md$', '辅助创作材料'),
    (r'^2072_史鉴对照表.*\.md$', '辅助创作材料'),
    (r'^2072_节级归属清单.*\.md$', '辅助创作材料'),
    (r'^2072_全文英译_待建词条清单.*\.md$', '英文版工程'),
    (r'^check_.*\.py$', '工程脚本与配置'),
    (r'^package(-lock)?\.json$', '工程脚本与配置'),
    (r'^\.gitignore$', '工程脚本与配置'),
]

# 目录级别规则：这些子目录不逐文件展开，只统计概况。
DIR_SUMMARY = {
    'website_prototype': '网站构建系统本体（build.py/check_entries.py/entries/external_works.json等）',
    'website': '网站构建产物',
    'history': '历史归档（旧版本快照，只增不改）',
    'outputs': '构建输出',
    '.git': None,       # 跳过，不计入索引
    '.github': None,
    '.vscode': None,
    '__pycache__': None,
    'scripts': '项目脚本目录（本生成器所在处）',
}

SKIP_EXACT = {'.gitignore-cache'}  # 占位，暂无

def human_size(n):
    for unit in ['B','KB','MB','GB']:
        if n < 1024:
            return f"{n:.0f}{unit}" if unit == 'B' else f"{n:.1f}{unit}"
        n /= 1024
    return f"{n:.1f}TB"

def classify(fname):
    for pattern, cat in RULES:
        if re.search(pattern, fname):
            return cat
    return '未分类（需要补充规则或人工归档）'

def scan():
    entries = os.listdir(ROOT)
    files = []
    dir_summaries = []
    for name in sorted(entries):
        full = os.path.join(ROOT, name)
        if os.path.isdir(full):
            if name in DIR_SUMMARY:
                label = DIR_SUMMARY[name]
                if label is None:
                    continue
                # 统计文件数（浅+深）
                count = 0
                for _root, _dirs, _fs in os.walk(full):
                    count += len(_fs)
                dir_summaries.append((name, label, count))
            else:
                dir_summaries.append((name, '（未登记的子目录，建议补充 DIR_SUMMARY 规则）', sum(len(fs) for _, _, fs in os.walk(full))))
            continue
        if name in SKIP_EXACT:
            continue
        stat = os.stat(full)
        files.append({
            'name': name,
            'size': stat.st_size,
            'mtime': datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc),
            'category': classify(name),
        })
    return files, dir_summaries

def group_by_category(files):
    groups = {}
    for f in files:
        groups.setdefault(f['category'], []).append(f)
    return groups

def render_markdown(files, dir_summaries):
    groups = group_by_category(files)
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    lines = []
    lines.append('# 2072 项目文件总目录（自动生成，勿手工编辑）')
    lines.append('')
    lines.append(f'生成时间：{now}　|　生成脚本：`scripts/generate_project_index.py`')
    lines.append('')
    lines.append('本文件是仓库根目录的自动盘点，不含内容判断。分类关系、版本沿革等需要人工判断的说明，')
    lines.append('见各分类下指向的专门文档（如文外文献的子分类和版本关系在 `2072_文外文献分类目录_v1.md` 里）。')
    lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('## 子目录概况')
    lines.append('')
    lines.append('| 目录 | 说明 | 文件数（含子层） |')
    lines.append('|---|---|---|')
    for name, label, count in dir_summaries:
        lines.append(f'| `{name}/` | {label} | {count} |')
    lines.append('')
    lines.append('---')
    lines.append('')
    # 固定分类展示顺序，未在此列表里的分类（含"未分类"）附加在最后
    order = [
        '正文基准版本', '决策与工作文件', '英文版工程', '技术规格附件',
        '文内文献规范（N-3，世界内虚构文本）', '反对文集（N-2，世界外批评）',
        '文外文献（现实世界参考文献）', '辅助创作材料', '工程脚本与配置',
    ]
    remaining = [c for c in groups if c not in order]
    for cat in order + sorted(remaining):
        if cat not in groups:
            continue
        lines.append(f'## {cat}')
        lines.append('')
        lines.append('| 文件 | 大小 | 最后修改 |')
        lines.append('|---|---|---|')
        for f in sorted(groups[cat], key=lambda x: x['name']):
            lines.append(f"| `{f['name']}` | {human_size(f['size'])} | {f['mtime'].strftime('%Y-%m-%d')} |")
        lines.append('')
    return '\n'.join(lines)

def render_html(files, dir_summaries):
    groups = group_by_category(files)
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    order = [
        '正文基准版本', '决策与工作文件', '英文版工程', '技术规格附件',
        '文内文献规范（N-3，世界内虚构文本）', '反对文集（N-2，世界外批评）',
        '文外文献（现实世界参考文献）', '辅助创作材料', '工程脚本与配置',
    ]
    remaining = [c for c in groups if c not in order]
    cats = order + sorted(remaining)
    rows = []
    for cat in cats:
        if cat not in groups:
            continue
        items = ''.join(
            f"<tr><td><a href='{f['name']}'>{f['name']}</a></td><td>{human_size(f['size'])}</td><td>{f['mtime'].strftime('%Y-%m-%d')}</td></tr>"
            for f in sorted(groups[cat], key=lambda x: x['name'])
        )
        rows.append(f"<h2>{cat}</h2><table><tr><th>文件</th><th>大小</th><th>最后修改</th></tr>{items}</table>")
    dir_rows = ''.join(f"<tr><td>{n}/</td><td>{l}</td><td>{c}</td></tr>" for n, l, c in dir_summaries)
    return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8"><title>2072 项目文件总目录</title>
<style>
body{{font-family:-apple-system,"Segoe UI",sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem;color:#222;background:#fafafa}}
h1{{font-size:1.4rem}} h2{{font-size:1.1rem;margin-top:2rem;border-bottom:1px solid #ddd;padding-bottom:.3rem}}
table{{border-collapse:collapse;width:100%;margin-bottom:1rem;font-size:.9rem}}
td,th{{border:1px solid #ddd;padding:.4rem .6rem;text-align:left}}
th{{background:#f0f0f0}} a{{color:#0b5cab;text-decoration:none}} a:hover{{text-decoration:underline}}
.meta{{color:#666;font-size:.85rem}}
</style></head><body>
<h1>2072 项目文件总目录</h1>
<p class="meta">自动生成，勿手工编辑。生成时间：{now}　|　脚本：scripts/generate_project_index.py</p>
<h2>子目录概况</h2>
<table><tr><th>目录</th><th>说明</th><th>文件数</th></tr>{dir_rows}</table>
{''.join(rows)}
</body></html>"""

def main():
    files, dir_summaries = scan()
    md = render_markdown(files, dir_summaries)
    html = render_html(files, dir_summaries)
    with open(os.path.join(ROOT, '项目文件总目录.md'), 'w', encoding='utf-8') as f:
        f.write(md)
    with open(os.path.join(ROOT, '项目文件总目录.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    unclassified = [f['name'] for f in files if f['category'].startswith('未分类')]
    print(f"生成完成：{len(files)} 个文件，{len(dir_summaries)} 个子目录概况。")
    if unclassified:
        print(f"未分类文件（{len(unclassified)}个，建议补充规则）：")
        for n in unclassified:
            print(f"  - {n}")

if __name__ == '__main__':
    main()
