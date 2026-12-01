# 实时特效规范
任务设计/制作/审查；对象和表达目标、触发结束、空间与视角、风格参考、设备/并发/性能预算待确认。

- 先传达真实信息（范围、方向、位置、状态、操作结果），轮廓和可读对比为首要；粒子、烟尘、拖尾等装饰不能误导判定。
- 按预警、触发、峰值、持续、结束绑定真实事件和实际时段。预警边界对应实际判定，UI状态是否保留明确；动画/特效不产生额外权威结果。取消、长帧、失焦、跳过不补陈旧事件。
- 重要信息占比、亮度、时长与重要性匹配；实际同屏检查关键信号、文字、角色/物体轮廓和控件。高频反馈收敛，峰值强对比留给关键结果；不依靠色彩单独传信息。
- 简单变化用属性动画、手绘变化序列帧、分散火花用粒子；复用材质与模板，明确挂点、排序、遮罩、循环与停止、对象回收。避免零面积/亚像素退化几何，不提交不可见无效图元。
- 测单个、连发、峰值并发；透明过绘、残留、重复触发与性能按目标设备值。降画质优先去装饰保留关键形状/时序，对号入座，不盲改。

输出：视觉目标、时序表（阶段｜事件/时间｜变化｜结束）、资源与接入、验收（场景｜操作｜预期｜实际）。审稿：时间或位置｜问题｜修改；未实测标待验证。
参考：[Riot VFX](https://www.riotgames.com/en/artedu/visual-effects)、[GDC VFX principles](https://media.gdcvault.com/gdc2017/Presentations/Chamberlin_Keyser_ArtisticPrinciplesVFX.pdf)、[Riot 可读性](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)、[Unity 图形性能](https://docs.unity.com/en-us/engine/6000.0/manual/analysis/graphics-performance-profiling)。
