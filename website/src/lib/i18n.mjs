// 英文渲染层的静态 UI 字符串与结构性标签翻译（D-132后落地）。
// 范围：导航/页脚/类型层标签等固定短语。不涉及词条内容本身——内容翻译在 entries frontmatter（_en 字段）
// 与英文合并稿（build.py extract_section_en）中，本文件只管"界面语言"。
// domain（领域，如"经济/国际金融"）等细粒度分类标签不在本轮翻译范围内，英文页仍显示中文原值（已知局限，见D-133）。

export const NAV_EN = [
  { key: 'home', label: 'Home' },
  { key: 'read', label: 'Full Text' },
  { key: 'entries', label: 'Entries' },
  { key: 'objections', label: 'Objections' },
  { key: 'documents', label: 'In-World Documents' },
  { key: 'slice', label: 'Time-Space Slice' },
  { key: 'stories', label: 'Stories' },
  { key: 'games', label: 'Games' },
  { key: 'discuss', label: 'Discuss' },
];

export const TYPE_EN = { 理论: 'Theory', 技术: 'Technology', 事件: 'Event', 概念: 'Concept', 索引: 'Index', 章节: 'Section' };
export const LAYER_EN = { 理论: 'Theory', 技术: 'Technology', 事件: 'Event' };
export const STATUS_EN = { '可用': 'Available', '筹备中': 'In Preparation', '规划中': 'Planned', '已发布': 'Published' };
export const KIND_EN = { 节号引用: 'Section Reference', 术语提及: 'Term Mention', 相关声明: 'Explicit Relation' };
export const CATEGORY_EN = { 反对: 'Objection', 文献: 'Document' };

export function typeLabel(zh) { return TYPE_EN[zh] || zh; }
export function layerLabel(zh) { return LAYER_EN[zh] || zh; }
export function statusLabel(zh) { return STATUS_EN[zh] || zh; }

// 未译内容的中文回退提示条：entries/[id].astro 与 read/[slug].astro 共用
export const NOT_TRANSLATED_NOTE =
  'This section has not yet been translated into English. Showing the original Chinese text below.';
