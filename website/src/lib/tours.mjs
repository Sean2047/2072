// 导览路径（渲染层导航策展，不改写任何词条内容；顺序可由作者随时调整）
// 每条路径 = 按阅读顺序排列的既有词条 id 列表。
export const tours = [
  {
    id: 'intro',
    title: '入门：多态社会是什么',
    desc: '从核心概念进入：多态社会为何出现、靠什么稳定、代价是什么。',
    steps: ['duotai-shehui', 'xianghu-hushi-junheng', 's1-2-4', 's1-4-4', 'yiyi-gongji', 's1-7-2'],
  },
  {
    id: 'bsc',
    title: '一条积分的一生：BSC 线',
    desc: '沿基本支持积分追踪 A1 体系的保障、财政与货币机制如何互相咬合。',
    steps: ['bsc', 'luoluqi', 's4-2-1', 's4-9-1', 's4-8-4', 's4-11-8', 's5-1-1', 's7-6-2'],
  },
  {
    id: 'turbulence',
    title: '动荡期：从台海到叙事战',
    desc: '事件层入口：一场冲突如何演练全书机制，动荡期如何终结。',
    steps: ['s7-5-4', 's7-1-6', 's7-4', 's7-2', 's7-6'],
  },
];

// 英文版导览路径（D-133：与中文tours共享steps，仅title/desc译出，供英文站entries/index.astro使用）
export const toursEn = [
  {
    id: 'intro',
    title: 'Getting Started: What Is the Polymorphic Society',
    desc: 'Enter through the core concepts: why the Polymorphic Society emerged, what keeps it stable, and at what cost.',
    steps: ['duotai-shehui', 'xianghu-hushi-junheng', 's1-2-4', 's1-4-4', 'yiyi-gongji', 's1-7-2'],
  },
  {
    id: 'bsc',
    title: 'The Life of a Credit: The BSC Thread',
    desc: 'Trace the Basic Support Credit to see how the A1 system’s social protection, fiscal, and monetary mechanisms interlock.',
    steps: ['bsc', 'luoluqi', 's4-2-1', 's4-9-1', 's4-8-4', 's4-11-8', 's5-1-1', 's7-6-2'],
  },
  {
    id: 'turbulence',
    title: 'The Turbulent Period: From the Taiwan Strait to the Narrative War',
    desc: 'An event-layer entry point: how one conflict rehearses the book’s mechanisms, and how the Turbulent Period ends.',
    steps: ['s7-5-4', 's7-1-6', 's7-4', 's7-2', 's7-6'],
  },
];
