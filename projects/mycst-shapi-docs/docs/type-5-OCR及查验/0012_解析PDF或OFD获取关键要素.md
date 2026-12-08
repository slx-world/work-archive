# 解析PDF或OFD获取关键要素

- 分类：OCR及查验
- 排序：12
- 路径：`/NEWKP/JXFPAPI/ReadInvoice`
- 来源文档：https://mycst.cn/shapi/index.html

## 请求参数

| 字段 | 类型 | 长度 | 必填 | 说明 |
| --- | --- | --- | --- | --- |
| `img` |  |  | 是 | 图像的Base64编码 |
| `lx` |  |  | 是 | PDF或OFD |
| `token` |  |  | 是 | token |

## 返回参数

| 字段 | 说明 |
| --- | --- |
| `FPDM` | 发票代码 |
| `FPHM` | 发票号码 |
| `KPRQ` | 开票日期 |
| `XYM` | 校验码 |
| `FPJE` | 发票金额 |
| `HJJE` | 合计金额 |

## 请求体示例

```json
IMG=[图像的Base64编码]&LX=[PDF或OFD]&token=
```

## 返回示例

```json
{
  "Result": "1",
  "Message": "成功。",
  "FPDM": "发票代码",
  "FPHM": "发票代码",
  "KPRQ": "发票代码",
  "XYM": "校验码",
  "FPJE": "发票金额",
  "HJJE": "合计金额"
}
```
