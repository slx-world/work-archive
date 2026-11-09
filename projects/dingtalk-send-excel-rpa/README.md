# 钉钉群聊发送 Excel（影刀 RPA 指令）

用钉钉企业内部应用机器人，把本地 `.xlsx` 上传并发送到群聊。封装成影刀可复用的自定义指令 `send_excel`。

## 目录

```text
dingtalk-send-excel-rpa/
├── send_dingtalk_excel.py       # 影刀指令：仅用标准库 urllib
├── test_send_dingtalk_excel.py  # 离线测试（mock，不发真实请求）
├── examples/params.example.json # 参数示例（虚构凭证）
└── docs/使用说明.md
```

## 输入输出

| 参数 | 必填 | 说明 |
| --- | --- | --- |
| `file_path` | 是 | 本地 `.xlsx` 完整路径 |
| `app_key` | 是 | 钉钉应用 AppKey |
| `app_secret` | 是 | 钉钉应用 AppSecret |
| `robot_code` | 是 | 机器人 RobotCode |
| `open_conversation_id` | 是 | 群聊 openConversationId |
| 返回值 `process_query_key` | | 钉钉受理凭证 processQueryKey；失败抛出异常 |

## 使用方式

把 `send_dingtalk_excel.py` 粘进影刀自定义指令集的 Python 模块，再按 [`docs/使用说明.md`](docs/使用说明.md) 配置输入输出。

```python
from send_dingtalk_excel import send_excel

process_query_key = send_excel(
    file_path,
    app_key,
    app_secret,
    robot_code,
    open_conversation_id,
)
```

无第三方依赖；影刀运行环境无需额外 `pip install`。

## 验证结果

```bash
python -m unittest discover -s projects/dingtalk-send-excel-rpa -v
```

离线测试覆盖参数校验、multipart 编码与三段接口调用顺序（取 token → 上传 → 发群消息）。测试使用 mock，**没有**对真实钉钉接口发过请求；影刀内真实发送需使用者在具备权限的环境联调。

## 已知限制

- 仅支持 `.xlsx`，不支持旧版 `.xls`。
- 依赖企业内部应用机器人权限与入群配置；`openConversationId` 需对应目标群。
- 大文件受钉钉媒体上传限制约束，本指令不做分片上传。

## 脱敏记录

示例中的 AppKey、AppSecret、RobotCode、openConversationId 均为 `DemoOnly` / `demo` / `cidDemo` 前缀的虚构值；未包含真实凭证、群信息或业务附件。详见仓库 `policy/本次资料更新脱敏记录.txt`。
