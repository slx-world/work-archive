# -*- coding: utf-8 -*-
"""
影刀 RPA 自定义指令：钉钉企业内部应用机器人，把本地 .xlsx 发到群聊。

用法：
1. 自定义指令 → 新建指令集 → 添加 Python 模块，粘贴本文件全部内容。
2. 「调用模块」选择 send_excel，绑定 5 个输入；返回值存到 process_query_key。
3. 仅用标准库，无需 pip 安装第三方包。

注意：影刀会在文件前插入包装代码，不能使用 from __future__；
最后一参不要写尾随逗号，否则会多解析出一个空输入。
"""

import json
import mimetypes
import os
import uuid
import urllib.error
import urllib.parse
import urllib.request

OAPI_BASE = "https://oapi.dingtalk.com"
API_BASE = "https://api.dingtalk.com/v1.0"


class DingTalkError(RuntimeError):
    """钉钉请求失败或响应缺少预期字段。"""


def _text(value):
    if value is None:
        return ""
    return str(value).strip()


def _http_json(method, url, action, field, headers=None, body=None, data=None):
    req_headers = dict(headers or {})
    payload = data
    if body is not None:
        payload = json.dumps(body, ensure_ascii=False).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json; charset=utf-8")

    request = urllib.request.Request(url, data=payload, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            status = getattr(response, "status", None) or response.getcode()
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        # media 上传 URL 可能带 access_token，异常信息里不要回显完整 URL。
        try:
            raw = exc.read().decode("utf-8")
            status = exc.code
        except Exception:
            raise DingTalkError("%s请求失败（HTTPError）" % action) from None
    except urllib.error.URLError:
        raise DingTalkError("%s请求失败（URLError）" % action) from None

    try:
        result = json.loads(raw) if raw else {}
    except ValueError:
        raise DingTalkError("%s返回非 JSON 响应（HTTP %s）" % (action, status)) from None
    if not isinstance(result, dict):
        raise DingTalkError("%s返回的 JSON 格式异常" % action)

    errcode = result.get("errcode", 0)
    if not (200 <= int(status) < 300) or errcode not in (0, "0"):
        code = result.get("code") or (errcode if errcode not in (0, "0") else None)
        detail = "，钉钉错误码 %s" % code if code else ""
        raise DingTalkError("%s失败（HTTP %s%s）" % (action, status, detail))

    value = result.get(field)
    if not isinstance(value, str) or not value.strip():
        raise DingTalkError("%s返回的响应缺少有效的 %s" % (action, field))
    return value


def _encode_multipart(file_name, file_bytes, content_type):
    boundary = "----YingdaoDingTalkBoundary%s" % uuid.uuid4().hex
    disposition = (
        'Content-Disposition: form-data; name="media"; filename="%s"'
        % file_name.replace('"', "")
    )
    parts = [
        ("--" + boundary).encode("ascii"),
        disposition.encode("utf-8"),
        ("Content-Type: %s" % content_type).encode("ascii"),
        b"",
        file_bytes,
        ("--" + boundary + "--").encode("ascii"),
        b"",
    ]
    body = b"\r\n".join(parts)
    headers = {"Content-Type": "multipart/form-data; boundary=%s" % boundary}
    return body, headers


def send_excel(
    file_path,
    app_key,
    app_secret,
    robot_code,
    open_conversation_id
):
    """
    上传并发送本地 .xlsx 到钉钉群聊
    * @param file_path,本地 .xlsx 文件完整路径
    * @param app_key,钉钉应用 AppKey
    * @param app_secret,钉钉应用 AppSecret
    * @param robot_code,机器人 RobotCode
    * @param open_conversation_id,群聊 openConversationId
    * @return `process_query_key`,钉钉受理凭证 processQueryKey
    """
    path = _text(file_path).strip('"').strip("'")
    app_key = _text(app_key)
    app_secret = _text(app_secret)
    robot_code = _text(robot_code)
    open_conversation_id = _text(open_conversation_id)

    if not path:
        raise ValueError("file_path 不能为空")
    if not path.lower().endswith(".xlsx"):
        raise ValueError("请选择 .xlsx 文件。旧版 .xls 需先另存为 .xlsx。")
    if not os.path.isfile(path):
        raise ValueError("找不到文件 %s" % path)
    if os.path.getsize(path) == 0:
        raise ValueError("文件为空 %s" % path)
    if not all((app_key, app_secret, robot_code, open_conversation_id)):
        raise ValueError("app_key、app_secret、robot_code、open_conversation_id 均为必填")

    file_name = os.path.basename(path)
    content_type = mimetypes.guess_type(file_name)[0] or "application/octet-stream"
    with open(path, "rb") as handle:
        file_bytes = handle.read()

    access_token = _http_json(
        "POST",
        "%s/oauth2/accessToken" % API_BASE,
        "获取应用凭证",
        "accessToken",
        body={"appKey": app_key, "appSecret": app_secret},
    )

    upload_url = "%s/media/upload?%s" % (
        OAPI_BASE,
        urllib.parse.urlencode({"access_token": access_token, "type": "file"}),
    )
    multipart_body, multipart_headers = _encode_multipart(
        file_name, file_bytes, content_type
    )
    media_id = _http_json(
        "POST",
        upload_url,
        "上传 Excel",
        "media_id",
        headers=multipart_headers,
        data=multipart_body,
    )

    msg_param = json.dumps(
        {"mediaId": media_id, "fileName": file_name, "fileType": "xlsx"},
        ensure_ascii=False,
    )
    return _http_json(
        "POST",
        "%s/robot/groupMessages/send" % API_BASE,
        "发送群文件消息",
        "processQueryKey",
        headers={"x-acs-dingtalk-access-token": access_token},
        body={
            "robotCode": robot_code,
            "openConversationId": open_conversation_id,
            "msgKey": "sampleFile",
            "msgParam": msg_param,
        },
    )
