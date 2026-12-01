# ADR-0004 音频总线、首次手势与事件生命周期
状态：中性音频技术探针具原生软件验证，真实Web/物理设备待测。

Godot 4.7.2 Web sample mixer曾发生动态append/reorder造成音频无输出。通用方法：先一次设置固定 bus count，再按从根到子命名/连接；不动态增加或移动既定总线。Master唯一根，建议SFX下分UI/Action/Alert，独立Ambience/Music（只是技术职责，并不要求游戏有战斗或环境声）。Web实际播放模式、引擎版本固定。未经人类第一次输入不能autoplay；声音开关与浏览器context区别，Test Sound在明确点击后且未静音才请求，不冒充已听到。
活动循环重入应幂等、暂停/后台或切换清尾音，不补播过期cue。当前无真实游戏音效、循环或素材；技术探针临时生成短纯音，仅检测声道/请求路径。正式素材按音频规范输出授权、母版/运行版、实际WAV导入与混音。
出处：Godot官方[Web Audio](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html#audio-playback)、[4.7.2 audio_server](https://github.com/godotengine/godot/blob/4.7.2-stable/servers/audio/audio_server.cpp)、[issue 119026](https://github.com/godotengine/godot/issues/119026)（前项目实测归因，不代表未来仍有该bug）。
