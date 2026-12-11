import io
import json
import unittest
from unittest.mock import patch
import zhixu

class ReplicaTests(unittest.TestCase):
    def test_profile_is_loaded(self):
        s = zhixu.instructions()
        for marker in ("第十三章", "深度思考与智能执行规则", "知序公开运行配置", "知序视觉手册"):
            self.assertIn(marker, s)

    def test_schedule_disables_external_actions(self):
        s = json.loads((zhixu.ROOT / "config" / "schedule.json").read_text())
        self.assertEqual(s["publish_targets"], ["06:30", "18:30"])
        self.assertFalse(s["publish_enabled"] or s["interaction_enabled"])
        self.assertIsNone(s["expires_after_minutes"])

    def test_mock_chat_request(self):
        body = {"output": [{"type": "reasoning"}, {"type": "message", "content": [
            {"type": "output_text", "text": "我是知序。"}]}]}
        with patch("zhixu.request.urlopen", return_value=io.BytesIO(json.dumps(body).encode())) as fake:
            self.assertEqual(zhixu.reply("fake", "test-model", [{"role": "user", "content": "你好"}]), "我是知序。")
            req = fake.call_args.args[0]
            self.assertEqual(req.full_url, zhixu.URL)
            self.assertFalse(json.loads(req.data)["store"])

    def test_no_text_is_not_success(self):
        with self.assertRaises(RuntimeError):
            zhixu.response_text({"output": []})

if __name__ == "__main__":
    unittest.main()
