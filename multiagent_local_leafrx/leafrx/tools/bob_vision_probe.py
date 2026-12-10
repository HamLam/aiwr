"""Does Bob's gateway accept image content parts? (unverified capability)
Sends a 24x24 pure-red BMP (uncompressed, no CRC pitfalls) as a data URL and
asks for the dominant color. Decodes: VISION-OK / text-only / rejected."""
import base64
import json
import os
import ssl
import struct
import sys
import urllib.request

CERT = "/common/user_certificates/l/lamx0031"


def tiny_bmp(w=24, h=24, rgb=(255, 0, 0)):
    row = bytes(rgb) * w
    pad = (4 - (3 * w) % 4) % 4
    row += b"\x00" * pad
    pix = row * h
    off = 14 + 40
    hdr = b"BM" + struct.pack("<IHHI", off + len(pix), 0, 0, off)
    dib = struct.pack("<IiiHHIIiiII", 40, w, h, 1, 24, 0, len(pix), 2835, 2835, 0, 0)
    return hdr + dib + pix


def ask(content_parts, maxtok=60):
    ctx = ssl.create_default_context()
    ctx.load_cert_chain(certfile=CERT, keyfile=CERT)
    body = json.dumps({
        "model": "Qwen3.8-27B-NVFP4",
        "messages": [{"role": "user", "content": content_parts}],
        "max_tokens": maxtok, "temperature": 0.0,
        "chat_template_kwargs": {"enable_thinking": False},
    }).encode()
    req = urllib.request.Request(
        "https://semantic.msi.umn.edu/v1/chat/completions", data=body,
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        r = urllib.request.urlopen(req, context=ctx, timeout=120)
        d = json.loads(r.read())
        return "OK", (d["choices"][0]["message"].get("content") or "").strip()
    except urllib.error.HTTPError as e:
        return "HTTP_%s" % e.code, e.read()[:300].decode("utf-8", "replace")
    except Exception as e:
        return "ERR", str(e)[:300]


data = base64.b64encode(tiny_bmp()).decode()
parts = [
    {"type": "text", "text": "Answer with exactly one color word."},
    {"type": "image_url", "image_url": {"url": "data:image/bmp;base64," + data}},
]
status, out = ask(parts)
print("multimodal probe:", status, "|", out)
