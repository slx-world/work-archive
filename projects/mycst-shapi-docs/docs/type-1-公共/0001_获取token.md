# 获取token

- 分类：公共
- 排序：1
- 路径：`/NEWKP/LOGIN/GetToken`
- 来源文档：https://mycst.cn/shapi/index.html

## 说明

1、获取到的ID,用于以下接口的header头的token参数。

 2、获取到的ID,前后是有[]括起来的，请不要去掉中括号。

 3、所有接口头部都需要加上token。

## 请求参数

| 字段 | 类型 | 长度 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| `UserName` |  |  | 是 | 用户名 |
| `Password1` |  |  | 是 | 密码 |

## 返回参数

| 字段 | 说明 |
| --- | --- |
| `Result` | 结果 |
| `Message` | 消息 |
| `ID` | token |

## 请求体示例

```json
UserName=demo_user&Password1=demo_password
```

## 返回示例

```json
{
  "Result": "1",
  "Message": "系统登陆成功。(000)",
  "CZYID": "demo_czyid",
  "Domain": "",
  "TEXT": "系统登陆成功。",
  "ID": "[REDACTED_DEMO_TOKEN]",
  "ChagePassword": "demo_value"
}
```

## 代码示例

原文档站提供了 curl/Java/PHP/Python 等调用模板。
本归档已省略具体代码，避免示例凭据进入仓库；请按请求参数自行组装调用。
