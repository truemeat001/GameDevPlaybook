# GameDev Playbook · 游戏开发手册

本仓库是后续独立游戏项目的制作规范与技术实践来源。案例提供方法与证据。各项目自行确定数值、玩法、美术、世界观与平台基线。

- **开始项目**：把 [AGENTS.md](AGENTS.md) 的执行约定落到项目根目录，锁定本手册版本，启用 [完整游戏制作流程与阶段门禁](standards/15-full-game-production-gates.md)，复制 [完整制作总控卡](templates/FULL-PRODUCTION-GATES.md) 和 [各专业强制证据门禁](templates/DISCIPLINE-GATES.md)，再填 [任务单](templates/ASSIGNMENT.md)、[试玩契约](templates/PLAYTEST-CONTRACT.md) 和 [发布检查单](templates/RELEASE-CHECKLIST.md)。
- **制作规范**：[完整索引](standards/README.md) · [高频踩坑与禁止项](standards/11-lessons-and-red-lines.md) · [AI 视觉与实机自检](standards/12-ai-visual-and-self-review.md) · [2D 骨骼动画](standards/13-2d-skeletal-animation.md) · [增量开发与平台证据](standards/14-incremental-production-evidence.md)。
- **数值案例**：[Desk Titans：点击、伙伴、金币、Boss 与转生](case-studies/desk-titans/balance-model.md)。
- [汐岚侧面移动动画复盘](case-studies/saltwind-courier/2d-animation.md)记录拆件比例、后坐感、摆臂、大衣遮挡和衔接的返修过程。新角色可复制 [2D 骨骼动画制作与审片单](templates/2d-skeletal-animation-review.md)。
- **技术方案**：[运行时边界](technical/0001-engine-and-boundaries.md) · [确定性逻辑](technical/0002-deterministic-runtime.md) · [图集与缓存](technical/0003-atlas-and-cache.md) · [音频生命周期](technical/0004-audio-lifecycle.md) · [构建与加载](technical/0005-build-and-loading.md)。

- [五款全屏玩法探索 G0–G1 案例](case-studies/fullscreen-exploration/g0-g1.md)：市场分线、独立反方、五款真实交互灰盒、反例保全及功能与玩家体验门槛。
- [剧情、关卡与谜题设计规范](standards/16-narrative-and-level-design.md)：专家一手方法、剧情与玩法依赖图、关卡卡片、首次盲测、独立门禁。

后续更新先在这里修订，写明来源、变更和验收，再按需要同步到各项目并记录采用的 commit SHA。已发布项目按版本迁移，不静默更改约束。仓库只收文档、原创工具和人工构造的测试数据；不收第三方安装包、逆向产物、发布私钥、账号数据或游戏素材。

- [制作总控强制专业门禁](standards/17-discipline-production-hard-gates.md)：全套UI（主界面、弹窗、二级及状态）、角色动画、VFX、音频、场景、关卡、实际运行，分别执行 P0–P5 证据链，不以功能过关代替整体质量。

- **发布硬门禁**：[机器可读放行表](templates/release-gate.example.json) · [使用方法](technical/0006-release-evidence-preflight.md) · [校验器](tools/check_release_gate.py)。每个目标包分别校验，缺项、非作者证据缺失或包SHA变化即阻断；不能代替独立审美和真实平台验收。

- **独立美术质量否决门**：[第18章](standards/18-independent-art-quality-gates.md)：独立美术总监、三案真实差异、同条件实机对照、逐项评分与技术/审美分签；适用于新项目和增量更新。
