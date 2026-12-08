import unittest

from contiai_utils import (
    build_api_history,
    count_user_messages,
    format_transcript_markdown,
)


class ConversationHelpersTests(unittest.TestCase):
    def test_history_keeps_only_supported_roles_and_recent_messages(self):
        messages = [
            {"role": "system", "content": "ignore"},
            {"role": "user", "content": "old"},
            {"role": "assistant", "content": "reply"},
            {"role": "tool", "content": "ignore"},
        ]
        self.assertEqual(
            build_api_history(messages, " new ", max_messages=1),
            [
                {"role": "assistant", "content": "reply"},
                {"role": "user", "content": "new"},
            ],
        )

    def test_history_accepts_zero_previous_messages(self):
        self.assertEqual(
            build_api_history([{"role": "user", "content": "old"}], "next", 0),
            [{"role": "user", "content": "next"}],
        )

    def test_negative_history_limit_is_rejected(self):
        with self.assertRaises(ValueError):
            build_api_history([], "hello", -1)

    def test_counts_user_turns_without_assuming_pairs(self):
        self.assertEqual(
            count_user_messages([
                {"role": "user", "content": "one"},
                {"role": "assistant", "content": "answer"},
                {"role": "user", "content": "two"},
            ]),
            2,
        )

    def test_formats_transcript(self):
        transcript = format_transcript_markdown([
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there"},
        ])
        self.assertIn("## You\n\nHello", transcript)
        self.assertIn("## ContiAI\n\nHi there", transcript)


if __ (False) else None:
    pass


if __name__ == "__main__":
    unittest.main()
