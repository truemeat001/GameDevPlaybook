# 发布硬门禁：机器校验 + 独立审美验收

本文件补充第15、17章，执行而非替代原流程。**未通过检查不得上传、替换生产包或宣布正式发布。** 功能、帧率、资源数量、阶段条件GO、诗意概念图皆不能替代每个专业的独立最终P4。

## 操作
1. 新项目开工复制 `templates/release-gate.example.json` 到项目 `docs/release-gate.json`；更新已发布项目也从本轮实际冻结包创建一份独立清单，锁版本与Playbook commit。
2. 先根据真实设计/代码/运行状态登记10个专业的完整ID范围，非作者查漏；尤其UI登记每个HUD、popup、secondary、有效/无效状态；动画登记角色×适用方向×动作；VFX和音频登记真实事件；工程登记每个目标平台 `platform/<id>`。每专业至少一个实际ID，禁止用一个笼统ID代表整套UI/动画。全体作者ID必须列入 `authors`，独立审查者不得是任何作者。
3. 每个适用ID都填写P0–P5：非作者审查者、无条件GO、具体结论、当前候选完整SHA256、相应原始证据文件路径和SHA。以前的P0–P2证据可复用，但必须对当前候选重新确认未改变；不能把旧候选的P3/P4/P5直接抄给新包。证据文件在私有项目自己的QA目录或解包后的持久检查点，不能只写远端URL或计划。每证据另备独立类型化 JSON 见 证据签注模板；签注也计算SHA，绑定项目/版本/渠道/平台/候选/source+Playbook commit/专业/实际ID/阶段/审查者/证据种类/原始文件及哈希。P4实际与审美文件不能复用作者P3文件。
4. 明确不适用的专业需P0范围、独立scope证据、具体理由和当前候选SHA；玩法、UI、工程、商店放行不能整项排除。个别动作/状态不适用，在P0范围证据注明原因，由独立人核实没有遗漏。（例如无战斗的作品无需攻击，但不能省移动/失败/完成的真实适用动作。）不因缺环境而标不适用。用户单独授权公开测试包时也必须完成该测试包真实声明范围的全部适用门禁，不能把测试版例外迁移到正式平台。
5. 每份清单只对应一个实际发布包和一个明确目标平台；Web/Windows分别建清单分别验证。工程最终按该包声明目标平台逐项实测；所有专业与目标包SHA绑定。制作人确认远端恢复、回退、实际授权并由非作者总审签字。任何NO-GO/待测/条件GO/缺文件/错误SHA/未覆盖ID即阻断。
6. 在上传前运行：
   ```sh
   python3 tools/check_release_gate.py docs/release-gate.json --root evidence/release --package dist/final.zip --platform web
   ```
   新项目复制固定版本工具或钉住手册路径运行；保留完整stdout和退出码，随后核查远端备份，只有退出0且真实非作者结论GO才进入上传。非零不上传；改候选包后必须重新验收、重绑SHA并重跑。不允许手动改包后沿用旧通过纪录。

## 证据签注格式（每条独立JSON）
在 `evidence/release/` 中保存原始实际截图/视频/报告、原始资源索引或授权证明，再由真实审查者为该条写签注，字段形如：
```json
{
  "schema_version": 1,
  "project": "实际项目",
  "version": "实际版本",
  "channel": "itch.io",
  "platform": "web",
  "candidate_sha256": "真实64位SHA",
  "source_commit": "真实40位commit",
  "playbook_commit": "真实40位commit",
  "scope": {"discipline":"ui","item":"modal/retry","phase":"P4"},
  "reviewer":"实际独立审查人ID",
  "kind":"independent_actual",
  "artifact_path":"ui/retry-actual-p4.mp4",
  "artifact_sha256":"原始视频真实SHA",
  "conclusion":"真实输入及取消/确认/焦点/恢复的具体结果"
}
```
上面的字符串是格式示意，不是可通过的证据。每条清单记录包含 `kind`, `path`, `sha256`, `attestation_path`, `attestation_sha256`。专业范围签注 scope.item 为 `__inventory__`（不适用为 `__not_applicable__`），phase 为 P0；最终放行 scope 为 store_release / __final_release__ / P5，reviewer 使用该轮独立总审ID。

## 机器检查边界
- Python3标准库，无外部服务；校验安全相对本地文件路径、非空、SHA-256、实际待上传包、完整专业及覆盖ID、严格阶段枚举、独立类型化签注、当前候选绑定、各作者和评审分离、实际单平台包、授权字段及明确回退。
- `release.rollback_mode`：已有版本用 `previous_package`，对应 `rollback_sha256` 必须和本地rollback证据文件SHA相符；首发用 `unpublish_first_release` 并写撤下方案，不造旧包；两者均需要真实独立核查商店发布历史文件及签注。已有版本回退包必须是实际归档/可执行包且SHA不同于当前候选。
- 证据类型：P0 scope + benchmark；P1 design + acceptance_contract；P2 editable_source + asset_manifest；P3 actual_runtime + runtime_capture；P4 independent_actual + independent_quality；P5 coverage_audit + remote_restore。独立审查必须确认文件内容符合标签；允许一份真实综合报告承载多个相邻证据类型，但每条有唯一签注，P4必须另采集而非复用P3。同样，授权应为真正用户指令的持久记录，发布历史来自实际平台。签注不是加密签名，不能用虚构人名或自动填写GO冒充独立判断。
- 程序**不**验证图像相关性、真实玩法、审美、真人、签字人实际身份或远端可恢复，仅检查记录和字节一致。独立人必须亲自验证证据内容、原速实机及真实玩家/设备边界；制作人不能用脚本退出0替代审美签字。
- 检查器本身不上传，也不能阻止用户手动从独立网站上传；在我们的发布工作流中是强制前置阻断，而不是声称已安装平台级强制权限。不得绕过。
- `tests/test_release_gate.py` 是人工构造测试（非实际发布证据），测试：`PYTHONPATH=tools python3 -m unittest discover -s tests -p test_release_gate.py`。
