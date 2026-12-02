# GameDev Playbook · 游戏开发手册

本仓库是后续独立游戏项目的制作规范与技术实践来源。Desk Titans 案例只给方法和证据，不作为其他游戏的数值、玩法、美术、世界观或平台基线。

- **开始项目**：把 [AGENTS.md](AGENTS.md) 的执行约定落到项目根目录，锁定本手册版本，再填 [任务单](templates/ASSIGNMENT.md)、[试玩契约](templates/PLAYTEST-CONTRACT.md) 和 [发布检查单](templates/RELEASE-CHECKLIST.md)。
- **制作规范**：[完整索引](standards/README.md) · [高频踩坑与禁止项](standards/11-lessons-and-red-lines.md) · [AI 视觉与实机自检](standards/12-ai-visual-and-self-review.md) · [2D 骨骼动画](standards/13-2d-skeletal-animation.md)。
- **数值案例**：[Desk Titans：点击、伙伴、金币、Boss 与转生](case-studies/desk-titans/balance-model.md)。
- **技术方案**：[运行时边界](technical/0001-engine-and-boundaries.md) · [确定性逻辑](technical/0002-deterministic-runtime.md) · [图集与缓存](technical/0003-atlas-and-cache.md) · [音频生命周期](technical/0004-audio-lifecycle.md) · [构建与加载](technical/0005-build-and-loading.md)。

后续更新先在这里修订，写明来源、变更和验收，再按需要同步到各项目并记录采用的 commit SHA。已发布项目按版本迁移，不静默更改约束。仓库只收文档、原创工具和人工构造的测试数据；不收第三方安装包、逆向产物、发布私钥、账号数据或游戏素材。
