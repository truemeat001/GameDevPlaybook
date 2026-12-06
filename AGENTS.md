# 新项目执行约定

1. 在项目根记录所采用的 GameDev Playbook commit SHA、目标平台、制作人、项目差异及理由；跨项目仅迁移规范和技术，不迁玩法、角色、数值、画风、素材、授权和发布状态。
2. 开工前选定 [相关章节](standards/README.md)，冻结可测目标、真实入口、候选范围和失败退出条件。先记录基线；不清楚的点标待确认，不编设定。
3. 职责分开：对标提案（证据和建议）→反方（反例、成本和边界）→实现（清晰所有权，可并行）→独立验收（冻结包和真实入口）→制作人（返修、整合、放行、回滚）。实行独立验收时，实施者不能给自己签最终通过；不因 AI 高效率而跳过集成，也不因想象中的人工工期随意砍需求。
4. 每轮给出可复现证据：源 commit、实际包 SHA-256、入口、运行环境、步骤、结果、未验证项。区分静态检查、模拟、真浏览器、目标平台实机和真人偏好；后两种不能用前几种冒充。
5. 重大进展及时备份到该项目自己的私有开发分支，确认远端 SHA、LFS 对象和 fresh clone 可重建。只在适用授权下发布、改权限或联络玩家；签名、平台政策与安全防护不可绕过。

6. 所有新游戏默认启用 [完整制作流程与阶段门禁](standards/15-full-game-production-gates.md)，开始即复制 [完整制作总控卡](templates/FULL-PRODUCTION-GATES.md)。制作人主动排查每一项（包括角色服装、字体、UI、动作、VFX、音频、完整内容、真实平台与上架），独立Agent签阶段证据，明确不适用的才记录理由跳过；不等待用户重复提醒，不额外设置重复用户审批。

7. 各专业按[第17章强制证据门禁](standards/17-discipline-production-hard-gates.md)与[专业交付矩阵](templates/DISCIPLINE-GATES.md)执行 P0–P5，不允许以功能过关替代UI、动画、VFX、音频、关卡的专业独立验收；主HUD不能代表弹窗/二级UI。无真实资源、实机与独立证据即不得标阶段完成。

8. 每次正式发布/更新，复制 [机器放行表](templates/release-gate.example.json)，按[发布证据预检](technical/0006-release-evidence-preflight.md)登记全专业实际ID、独立证据和候选。上传前强制运行 `python3 tools/check_release_gate.py docs/release-gate.json --root evidence/release --package <实际包> --platform <平台>`；非零直接阻断。每平台单独表、实际包、哈希、非作者审美和授权，退出0不是发布授权，不可手动绕过。

9. 执行 [独立美术质量否决门](standards/18-independent-art-quality-gates.md)：真实对标、三种实质不同设计、同条件实机对照、独立审美与技术分别签字、逐项最低品质阈值；美术总监和总审均非候选作者。任何关键质量NO-GO一律阻断，不得以功能通过或机器预检替代。
