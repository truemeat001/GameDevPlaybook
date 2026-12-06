# 16 剧情、关卡与谜题设计制作规范

此章为基于公开专家方法的项目内综合规范，不声称是所有 AAA 工作室共同内部流程。任何类型项目按其内容适用：动作/经营可用世界状态叙事，不强制对白；叙事解谜则必须建立证据和状态依赖。

## 一手参考与可迁移方法

- Evan Hill, Naughty Dog《The Last of Us Part II》Museum Flashback（GDC 2022）：与编剧拆故事、blockout、即兴迭代、锁设计、跨职能制作、试玩精修。https://gdcvault.com/play/1027683/Level-Design-Summit-Designing-the
- Marianne Hayden，《Uncharted: The Lost Legacy》：设计与故事互相影响，不是先写脚本后填关卡。https://gdcvault.com/play/1025652/Design-vs-Story-How-Uncharted
- Jolie Menzel, Ubisoft：空间、节奏、布景承载情绪；谜题让玩家以行为参与叙事。https://gdcvault.com/play/1023139/Level-Design-Workshop-Solving-Puzzle ; https://media.gdcvault.com/gdc2017/Presentations/Menzel_Narrative%20Approach%20Level%20Design.pdf
- Kim Swift / Erik Wolpaw，Valve《Portal》：从第一周即测粗糙版本。https://media.gdcvault.com/GD_Mag_Archives/GDM_April_2008.pdf#page=6
- Jon Ingold, inkle，《Heaven's Vault》：以状态与证据约束内容，适配不同发现顺序。https://www.gdcvault.com/play/1025392/contactUs
- Patrick Traynor，《Patrick's Parabox》：从规则系统发掘谜题设计空间。https://gdcvault.com/play/1034267/System-Centric-Puzzle-Design-in
- Daniel Wewerinke, Guerrilla，《Horizon Forbidden West》遗迹环境谜题：概念到 blockout、跨职能、测试迭代。https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Wewerinke_Daniel_CreatingEnvironmentalPuzzles.pdf
- Xbox Accessibility Guidelines：必需信号的多感官表达及可选帮助。https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109

引用基于公开讲座摘要、公开材料，不得把未观看的付费演讲细节写成已读。

## 阶段门禁（与第15章并行）

1. 主题与人物：主题、欲望、阻力、代价、冲突、玩家动词、可见后果。锁定世界规则、角色知识与时间线；明确哪些内容可以由玩家改变。
2. 双向编排：以章节节拍+机制依赖有向图设计，列每关引入/练习/变式/组合/反转；检查每个先决条件可获得，分支可达、无循环死锁；情绪曲线与难度曲线分开。审查删除一关是否损失新认知或关键决策，若无则压缩。
3. 每关卡片：ID、叙事前状态、意图、玩家动词、规则与先决条件、初始布局、关键线索、预期推理、可行解/替代解、负例、错误反馈、可逆性、重试点、完成后世界/证据、估计时长、镜头/声音/演出需求；目标时间标为计划，不当成测试。
4. 灰盒：实际运行，作者及非作者验证正常/错误路径、状态与资源守恒、分支与通关；测试前锁验收合约。新机制首先做独立最小切片；只看源码不是玩家测试。不以知道答案的执行时长估计陌生人用时。
5. 体验验证：陌生 Agent 不读源码/攻略，仅观察屏幕与正常输入，逐项记录首次理解目标、首次正确动作、探索/误操作、卡点、可见反馈、手感和继续意愿。标注 Agent 代理，工具/网络等待不可当真人耗时。真人盲测应分别记录首次使用、任务复述、完成、提示、退出/原因；小样本仅方向信号，不宣称留存或市场偏好。键鼠/触屏、声音静音、颜色替代、暂停/重试、提示默认不剧透均按适用范围测试。无法进行真人验证应写明。
6. 设计锁定后原画/灯光/动画/VFX/UI/声音制作：同相机/尺寸，先概念和目标画面后正式独立资产；确保互动要素和真实反馈不被装饰遮挡。概念/模拟/实机严格区分。作者实际运行与非作者复验，剧情完整、真实状态、可达所有合法结局、错误不可软锁、存档/重试正确。关卡计划 GO 只准下一个切片，不等于发行 GO。

## 独立审查

核心决策25；叙事因果20；关卡递进差异20；范围及证据15；美术可读性10；无障碍10。建议计划门槛80且前三项各至少70%，不是行业标准或品质定量结论。证据不实/机制不可验证则 NO-GO。缺少真人或实机时不得称对应测试通过。各阶段报告附来源、版本和负例，修订保留旧证据。
