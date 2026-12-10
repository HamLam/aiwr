"""Minimal OpenAI-compatible chat client with mTLS. Stdlib only (no requests)."""
import json
import ssl
import time
import urllib.error
import urllib.request


class ChatError(RuntimeError):
    pass


def _make_context(cert_file):
    ctx = ssl.create_default_context()
    if cert_file:
        # MSSI gateway: client cert and key live in the same PEM file.
        ctx.load_cert_chain(certfile=cert_file, keyfile=cert_file)
    return ctx


class Client:
    def __init__(self, base_url, model, cert_file=None, timeout=600, extra_body=None):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout
        self.extra_body = extra_body or {}
        self._ctx = _make_context(cert_file)

    def chat(self, messages, max_tokens=1024, temperature=0.0, stream=True, timeout=None):
        """Send a chat completion request.

        Returns dict: text (content only), reasoning (thinking tokens if any),
        ttft_s, total_s, gen_toks_s, prompt_tokens, completion_tokens, finish_reason.
        """
        body = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": stream,
        }
        if stream:
            body["stream_options"] = {"include_usage": True}
        body.update(self.extra_body)
        req = urllib.request.Request(
            self.base_url + "/chat/completions",
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        t0 = time.monotonic()
        try:
            resp = urllib.request.urlopen(req, context=self._ctx, timeout=timeout or self.timeout)
        except urllib.error.HTTPError as e:
            detail = e.read()[:2000].decode("utf-8", "replace")
            raise ChatError("HTTP %s: %s" % (e.code, detail)) from None
        except Exception as e:
            raise ChatError(str(e)) from None

        if not stream:
            payload = json.loads(resp.read().decode("utf-8"))
            t1 = time.monotonic()
            return self._result(payload, ttft=t1 - t0, total=t1 - t0)

        text_parts = []
        reasoning_parts = []
        ttft = None
        usage = None
        finish = None
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[len("data:"):].strip()
            if data == "[DONE]":
                break
            try:
                chunk = json.loads(data)
            except json.JSONDecodeError:
                continue
            choices = chunk.get("choices") or []
            if not choices:
                if chunk.get("usage"):
                    usage = chunk["usage"]
                continue
            delta = choices[0].get("delta") or {}
            piece = delta.get("content") or ""
            if piece:
                if ttft is None:
                    ttft = time.monotonic() - t0
                text_parts.append(piece)
            rpiece = delta.get("reasoning_content") or ""
            if rpiece:
                reasoning_parts.append(rpiece)
            if choices[0].get("finish_reason"):
                finish = choices[0]["finish_reason"]
            if chunk.get("usage"):
                usage = chunk["usage"]
        total = time.monotonic() - t0
        payload = {
            "choices": [{"message": {"content": "".join(text_parts)}, "finish_reason": finish}],
            "usage": usage,
        }
        result = self._result(payload, ttft=ttft or total, total=total)
        result["reasoning"] = "".join(reasoning_parts)
        return result

    @staticmethod
    def _result(payload, ttft, total):
        text = ""
        finish = None
        if payload.get("choices"):
            ch = payload["choices"][0]
            text = (ch.get("message") or {}).get("content") or ""
            finish = ch.get("finish_reason")
        usage = payload.get("usage") or {}
        gen_tokens = usage.get("completion_tokens")
        prompt_tokens = usage.get("prompt_tokens")
        span = total - ttft
        tok_s = (gen_tokens / span) if (gen_tokens and span > 0.05) else None
        return {
            "text": text,
            "reasoning": "",
            "finish_reason": finish,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": gen_tokens,
            "ttft_s": round(ttft, 3),
            "total_s": round(total, 3),
            "gen_toks_s": round(tok_s, 2) if tok_s is not None else None,
        }
