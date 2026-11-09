# -*- coding: utf-8 -*-
"""send_dingtalk_excel 离线测试：mock 网络请求，不访问真实钉钉接口。"""
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import send_dingtalk_excel as mod


class FakeResp(io.BytesIO):
    def __init__(self, payload, status=200):
        if isinstance(payload, dict):
            payload = json.dumps(payload).encode("utf-8")
        super(FakeResp, self).__init__(payload)
        self.status = status

    def getcode(self):
        return self.status

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


DEMO = {
    "app_key": "DemoOnlyAppKey",
    "app_secret": "DemoOnlyAppSecret",
    "robot_code": "dingdemo0001",
    "open_conversation_id": "cidDemoConversationIdXXXX",
}


def _write_xlsx(path, content=b"PK\x03\x04demo-xlsx"):
    with open(path, "wb") as handle:
        handle.write(content)


class ValidationTests(unittest.TestCase):
    def test_empty_path(self):
        with self.assertRaises(ValueError):
            mod.send_excel("", **DEMO)

    def test_rejects_non_xlsx(self):
        with tempfile.NamedTemporaryFile(suffix=".xls", delete=False) as tmp:
            tmp.write(b"demo")
            path = tmp.name
        try:
            with self.assertRaises(ValueError):
                mod.send_excel(path, **DEMO)
        finally:
            os.remove(path)

    def test_missing_file(self):
        with self.assertRaises(ValueError):
            mod.send_excel(r"C:\demo\no_such_file.xlsx", **DEMO)

    def test_empty_file(self):
        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
            path = tmp.name
        try:
            with self.assertRaises(ValueError):
                mod.send_excel(path, **DEMO)
        finally:
            os.remove(path)

    def test_missing_credentials(self):
        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
            tmp.write(b"demo")
            path = tmp.name
        try:
            with self.assertRaises(ValueError):
                mod.send_excel(path, "DemoOnlyAppKey", "", "dingdemo0001", "cidDemo")
        finally:
            os.remove(path)


class MultipartTests(unittest.TestCase):
    def test_encode_contains_media_field(self):
        body, headers = mod._encode_multipart("demo.xlsx", b"abc", "application/octet-stream")
        self.assertIn(b'name="media"', body)
        self.assertIn(b"filename=\"demo.xlsx\"", body)
        self.assertTrue(headers["Content-Type"].startswith("multipart/form-data; boundary="))


class SendFlowTests(unittest.TestCase):
    def test_success_returns_process_query_key(self):
        responses = [
            FakeResp({"accessToken": "demo_access_token"}),
            FakeResp({"errcode": 0, "media_id": "@demo_media_id"}),
            FakeResp({"processQueryKey": "demo_process_query_key"}),
        ]

        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
            _write_xlsx(tmp.name)
            path = tmp.name

        try:
            with mock.patch("urllib.request.urlopen", side_effect=responses) as urlopen:
                key = mod.send_excel(path, **DEMO)
            self.assertEqual(key, "demo_process_query_key")
            self.assertEqual(urlopen.call_count, 3)

            token_req = urlopen.call_args_list[0][0][0]
            self.assertIn("/oauth2/accessToken", token_req.full_url)

            upload_req = urlopen.call_args_list[1][0][0]
            self.assertIn("/media/upload", upload_req.full_url)
            self.assertIn("access_token=demo_access_token", upload_req.full_url)
            self.assertTrue(
                upload_req.headers.get("Content-type", "").startswith("multipart/form-data")
            )

            send_req = urlopen.call_args_list[2][0][0]
            self.assertIn("/robot/groupMessages/send", send_req.full_url)
            self.assertEqual(
                send_req.headers.get("X-acs-dingtalk-access-token"),
                "demo_access_token",
            )
            body = json.loads(send_req.data.decode("utf-8"))
            self.assertEqual(body["robotCode"], DEMO["robot_code"])
            self.assertEqual(body["msgKey"], "sampleFile")
            msg_param = json.loads(body["msgParam"])
            self.assertEqual(msg_param["mediaId"], "@demo_media_id")
            self.assertEqual(msg_param["fileType"], "xlsx")
            self.assertTrue(msg_param["fileName"].endswith(".xlsx"))
        finally:
            os.remove(path)

    def test_token_error(self):
        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
            _write_xlsx(tmp.name)
            path = tmp.name
        try:
            with mock.patch(
                "urllib.request.urlopen",
                return_value=FakeResp({"errcode": 40001, "errmsg": "bad"}, status=400),
            ):
                with self.assertRaises(mod.DingTalkError):
                    mod.send_excel(path, **DEMO)
        finally:
            os.remove(path)

    def test_network_error(self):
        import urllib.error

        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
            _write_xlsx(tmp.name)
            path = tmp.name
        try:
            with mock.patch(
                "urllib.request.urlopen",
                side_effect=urllib.error.URLError("down"),
            ):
                with self.assertRaises(mod.DingTalkError):
                    mod.send_excel(path, **DEMO)
        finally:
            os.remove(path)


class ExampleFileTests(unittest.TestCase):
    def test_params_example_uses_demo_placeholders(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "examples", "params.example.json"), encoding="utf-8") as handle:
            data = json.load(handle)
        for key in ("app_key", "app_secret", "robot_code", "open_conversation_id"):
            value = str(data[key]).lower()
            self.assertTrue(
                value.startswith(("demo", "ciddemo", "dingdemo")),
                msg="%s=%s" % (key, data[key]),
            )


if __name__ == "__main__":
    unittest.main()
