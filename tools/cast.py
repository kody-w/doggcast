#!/usr/bin/env python3
"""Mint a cast frame: a video published on this channel, content-addressed and chained.

Usage: python3 tools/cast.py <videos/file.mp4> "<title>" "<description>"
The frame records the file's sha256 and the global tick it was published under —
the film itself becomes a verifiable entry on the network.
"""
import json, sys, hashlib, pathlib, datetime, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rapp as R, chainio

ROOT = pathlib.Path(__file__).resolve().parent.parent
STREAM = "cast:@kody-w/doggcast"
SPINE = "https://raw.githubusercontent.com/kody-w/dogg/main/ticks/HEAD.json"

def utc():
    n = datetime.datetime.now(datetime.timezone.utc)
    return n.strftime("%Y-%m-%dT%H:%M:%S.") + f"{n.microsecond // 1000:03d}Z"

def main():
    path, title, desc = sys.argv[1], sys.argv[2], sys.argv[3]
    p = ROOT / path
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    with urllib.request.urlopen(SPINE, timeout=10) as r:
        tick = json.loads(r.read().decode())
    d = ROOT / "casts"
    chain = chainio.load_chain(d) if (d / "HEAD.json").exists() else []
    head = chain[-1] if chain else None
    payload = {"title": title, "description": desc, "file": path,
               "bytes": p.stat().st_size, "sha256": h,
               "tick": tick["count"] - 1, "tick_frame": tick["head_frame"],
               "published_utc": utc()}
    f = R.build_frame("cast.video", STREAM, (head["seq"] + 1) if head else 0,
                      utc(), payload, prev=(head["payload_hash"] if head else None))
    ok, step, why = R.verify_frame(f, head=head, stream_id_of_record=STREAM)
    if not ok:
        raise ValueError(f"invalid cast frame: {step}: {why}")
    chainio.append_frame(d, f, STREAM)
    print(f"cast {f['seq']}: {title} · sha256 {h[:16]}… @ tick {payload['tick']}")

if __name__ == "__main__":
    main()
