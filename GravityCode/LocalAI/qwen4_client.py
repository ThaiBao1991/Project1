#!/usr/bin/env python3
"""qwen4_client.py — SDK Python & CLI gọi AI Qwen4-35B-A3B Không Giới Hạn qua 4gbVramStrata.

Cách dùng trong bất kỳ dự án Python nào trên máy (MakingMovie, Game, VocabularyApp...):
    from qwen4_client import ask_qwen4, Qwen4Client

    # 1. Hỏi nhanh 1 dòng (tự bật server nếu chưa chạy):
    reply = ask_qwen4("Viết cảnh mở đầu phim hành động kịch tính...", preset="uncensored_creative")

    # 2. Streaming thời gian thực hoặc xuất JSON chuẩn:
    client = Qwen4Client()
    data = client.ask_json("Trích xuất danh sách nhân vật dưới dạng JSON", schema_hint='{"characters": [{"name": "..."}]}')

Cách dùng từ dòng lệnh (CLI):
    python -X utf8 qwen4_client.py "Giải thích cơ chế MoE A3B" --preset fast_chat
    python -X utf8 qwen4_client.py --interactive --preset uncensored_creative
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Iterator

from strata_hub import StrataHub, load_config

HERE = pathlib.Path(__file__).resolve().parent


class Qwen4Client:
    """Client chuẩn OpenAI/Strata kết nối tới 4gbVramStrata trên localhost."""

    def __init__(self, base_url: str | None = None, model: str | None = None, auto_start: bool = True) -> None:
        self.cfg = load_config()
        self.hub = StrataHub(self.cfg)
        self.base_url = (base_url or self.hub.base_url).rstrip("/")
        self.model = model or str(self.cfg.get("model_id", "qwen4-35b-a3b-ud-q3_k_xl"))
        self.auto_start = auto_start

    def ensure_ready(self) -> None:
        st = self.hub.server_status()
        if st["online"] and st["loaded"]:
            return
        if not self.auto_start:
            raise RuntimeError(f"Server 4gbVramStrata chưa bật tại {self.base_url}. Hãy chạy `python strata_hub.py start`.")
        res = self.hub.start_server(wait_ready=True)
        if not res.get("ok"):
            raise RuntimeError(res.get("error") or "Không thể khởi động 4gbVramStrata")

    def _build_payload(
        self,
        messages: list[dict[str, Any]],
        *,
        preset: str = "fast_chat",
        system: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
        stream: bool = False,
        extra: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        presets = self.cfg.get("presets", {})
        p = presets.get(preset) or presets.get("fast_chat") or {}
        sys_prompt = system if system is not None else p.get("system", "")
        final_msgs: list[dict[str, Any]] = []
        if sys_prompt and (not messages or messages[0].get("role") != "system"):
            final_msgs.append({"role": "system", "content": sys_prompt})
        final_msgs.extend(messages)

        eff = reasoning_effort if reasoning_effort is not None else p.get("reasoning_effort", "none")
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": final_msgs,
            "temperature": float(temperature if temperature is not None else p.get("temperature", 0.7)),
            "top_p": float(p.get("top_p", 0.9)),
            "max_tokens": int(max_tokens if max_tokens is not None else p.get("max_tokens", 2048)),
            "stream": stream,
        }
        if eff:
            payload["reasoning_effort"] = eff
        if extra:
            payload.update(extra)
        return payload

    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        preset: str = "fast_chat",
        system: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
        timeout: float = 300.0,
        extra: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        self.ensure_ready()
        payload = self._build_payload(
            messages,
            preset=preset,
            system=system,
            temperature=temperature,
            max_tokens=max_tokens,
            reasoning_effort=reasoning_effort,
            stream=False,
            extra=extra,
        )
        t0 = time.perf_counter()
        req = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        dt = max(0.001, time.perf_counter() - t0)
        choice = ((data.get("choices") or [{}])[0]).get("message") or {}
        content = str(choice.get("content") or "").strip()
        reasoning = str(choice.get("reasoning_content") or "").strip()
        usage = data.get("usage") or {}
        comp_tokens = int(usage.get("completion_tokens") or 0)
        return {
            "text": content,
            "reasoning": reasoning,
            "usage": usage,
            "elapsed_sec": round(dt, 2),
            "tokens_per_sec": round(comp_tokens / dt, 2) if comp_tokens > 0 else 0.0,
            "raw": data,
        }

    def stream_chat(
        self,
        messages: list[dict[str, Any]],
        *,
        preset: str = "fast_chat",
        system: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
        timeout: float = 300.0,
    ) -> Iterator[dict[str, str]]:
        """Generator trả về từng mảnh `{'kind': 'reasoning'|'content', 'text': '...'}` thời gian thực."""
        self.ensure_ready()
        payload = self._build_payload(
            messages,
            preset=preset,
            system=system,
            temperature=temperature,
            max_tokens=max_tokens,
            reasoning_effort=reasoning_effort,
            stream=True,
        )
        req = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "text/event-stream"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            for raw_line in resp:
                line = raw_line.decode("utf-8", errors="replace").strip()
                if not line or not line.startswith("data:"):
                    continue
                body = line[5:].strip()
                if body == "[DONE]":
                    break
                try:
                    chunk = json.loads(body)
                except Exception:
                    continue
                delta = ((chunk.get("choices") or [{}])[0]).get("delta") or {}
                r_txt = delta.get("reasoning_content")
                c_txt = delta.get("content")
                if r_txt:
                    yield {"kind": "reasoning", "text": str(r_txt)}
                if c_txt:
                    yield {"kind": "content", "text": str(c_txt)}

    def ask(self, prompt: str, *, preset: str = "fast_chat", system: str | None = None, **kwargs: Any) -> str:
        res = self.chat([{"role": "user", "content": prompt}], preset=preset, system=system, **kwargs)
        return res["text"]

    def ask_json(self, prompt: str, *, schema_hint: str = "", preset: str = "coding_agent") -> Any:
        full_prompt = prompt
        if schema_hint:
            full_prompt += f"\n\nChỉ trả về duy nhất JSON hợp lệ theo mẫu sau (không bọc giải thích thừa):\n{schema_hint}"
        res = self.chat(
            [{"role": "user", "content": full_prompt}],
            preset=preset,
            extra={"response_format": {"type": "json_object"}},
        )
        txt = res["text"].strip()
        m = re.search(r"```(?:json)?\s*(\{.*\}|\[.*\])\s*```", txt, re.S)
        if m:
            txt = m.group(1)
        return json.loads(txt)


def ask_qwen4(prompt: str, *, preset: str = "fast_chat", system: str | None = None, auto_start: bool = True) -> str:
    """Hàm tiện ích 1 dòng cho mọi script Python trên máy."""
    return Qwen4Client(auto_start=auto_start).ask(prompt, preset=preset, system=system)


def _interactive_loop(client: Qwen4Client, preset: str) -> int:
    print(f"=== Qwen4-35B-A3B Abliterated (4gbVramStrata) | Preset: {preset} ===")
    print("Gõ '/preset <tên>' để đổi chế độ, '/clear' xóa lịch sử, '/exit' để thoát.\n")
    history: list[dict[str, Any]] = []
    while True:
        try:
            user_in = input("\nBạn > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nTạm biệt!")
            return 0
        if not user_in:
            continue
        if user_in.lower() in ("/exit", "/quit"):
            return 0
        if user_in.lower() == "/clear":
            history.clear()
            print("[Đã xóa lịch sử hội thoại]")
            continue
        if user_in.lower().startswith("/preset "):
            new_p = user_in.split(None, 1)[1].strip()
            if new_p in client.cfg.get("presets", {}):
                preset = new_p
                print(f"[Đã chuyển sang preset: {preset}]")
            else:
                print(f"[Preset hợp lệ: {', '.join(client.cfg.get('presets', {}).keys())}]")
            continue

        history.append({"role": "user", "content": user_in})
        t0 = time.perf_counter()
        n_chunks = 0
        in_think = False
        reply_parts: list[str] = []
        print("Qwen4 > ", end="", flush=True)
        for piece in client.stream_chat(history, preset=preset):
            if piece["kind"] == "reasoning":
                if not in_think:
                    print("\n[Suy luận] ", end="", flush=True)
                    in_think = True
                print(piece["text"], end="", flush=True)
            else:
                if in_think:
                    print("\n\n[Trả lời] ", end="", flush=True)
                    in_think = False
                print(piece["text"], end="", flush=True)
                reply_parts.append(piece["text"])
                n_chunks += 1
        dt = max(0.001, time.perf_counter() - t0)
        print(f"\n  ({dt:.1f}s | ~{n_chunks / dt:.1f} chunks/s)")
        history.append({"role": "assistant", "content": "".join(reply_parts)})


def main() -> int:
    ap = argparse.ArgumentParser(description="CLI gọi Qwen4-35B-A3B Không Giới Hạn (4gbVramStrata)")
    ap.add_argument("prompt", nargs="?", help="Câu lệnh / yêu cầu gửi cho Qwen4")
    ap.add_argument(
        "--preset",
        default="fast_chat",
        choices=["fast_chat", "coding_agent", "deep_thinking", "uncensored_creative"],
        help="Chế độ vận hành",
    )
    ap.add_argument("--interactive", "-i", action="store_true", help="Chế độ trò chuyện liên tục")
    args = ap.parse_args()

    client = Qwen4Client(auto_start=True)
    if args.interactive or not args.prompt:
        return _interactive_loop(client, args.preset)

    t0 = time.perf_counter()
    for piece in client.stream_chat([{"role": "user", "content": args.prompt}], preset=args.preset):
        if piece["kind"] == "content":
            print(piece["text"], end="", flush=True)
    print(f"\n\n[Hoàn tất trong {time.perf_counter() - t0:.2f}s]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
