# (抽取平台)获取抽取平台token

- 分类：进项勾选
- 排序：21
- 路径：`/api/jcsk`
- 来源文档：https://mycst.cn/shapi/index.html

## 说明

json格式

## 请求参数

| 字段 | 类型 | 长度 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| `lx` |  |  | 是 | 固定传login |
| `UserName` |  |  | 是 | 抽取平台账号 |
| `Password1` |  |  | 是 | 抽取平台密码 |

## 返回参数

| 字段 | 说明 |
| --- | --- |
| `Result` | 结果 |
| `Message` | 消息 |
| `Code` | 消息代码 |
| `ID` | token |
| `CZYID` | 操作员ID |

## 请求体示例

```json
{
  "lx": "login",
  "UserName": "demo_value",
  "Password1": "demo_value"
}
```

## 返回示例

```json
{
  "Result": "1",
  "Message": "系统登陆成功。",
  "Code": "000",
  "ID": "[REDACTED_DEMO_TOKEN]",
  "CZYID": "demo_czyid"
}
```
