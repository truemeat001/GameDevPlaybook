# ADR-0003 图集元数据、锚点和呈现缓存
状态：图集契约校验/坐标转换、缓存隔离探针已实现；正式资产尚未生产。

统一原画布、Pivot 与偏移源像素。帧JSON记录原宽高、pivot、每帧atlas rect、裁剪offset、停留毫秒、loop、有效帧数；绘制时 destination=object_anchor+(offset-pivot)*scale，区域尺寸也乘scale。镜像围绕固定pivot，不以紧裁边框中心代替它。根据实际滤镜/极限缩放验证适当边缘外扩和alpha，源稿保持。
表现缓存按权威run generation/tick与实际布局/视角参数合适的key，重开/模型变更显式失效；结果副本，缓存结果不能写到模型，计时和可读性相同条件A/B。无实际目标场景前不预置资源size/性能提升数字。
