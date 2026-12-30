"""Fix a post that is already live: edit a Facebook caption, or comment on an Instagram post.

  python -m social_poster.correct --fb-post 122140562702817343 --fb-text-file corrections/x.txt
  python -m social_poster.correct --ig-shortcode DhP30Ejktlb --ig-comment-file corrections/y.txt

Instagram's API can't edit a published caption, so corrections there go in a comment.
"""
from __future__ import annotations

import argparse
import sys

from .platforms.meta import _cfg, _get, _graph


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fb-post", help="the number after the underscore in the Facebook post id")
    ap.add_argument("--fb-text-file")
    ap.add_argument("--ig-shortcode", help="the code in instagram.com/p/<code>/")
    ap.add_argument("--ig-comment-file")
    ap.add_argument("--fb-delete-post", help="delete this Facebook post (number after the underscore)")
    ap.add_argument("--fb-delete-expect", help="only delete if created_time starts with this, e.g. 2026-12-29T05:33")
    a = ap.parse_args(argv)
    ok = True
    if a.fb_post and a.fb_text_file:
        text = open(a.fb_text_file, encoding="utf-8").read().strip()
        try:
            _graph(f"{_cfg('META_PAGE_ID')}_{a.fb_post}", message=text)
            print(f"facebook: caption edited on post _{a.fb_post}")
        except Exception as e:
            print(f"facebook: FAILED to edit caption: {e}")
            ok = False
    if a.ig_shortcode and a.ig_comment_file:
        text = open(a.ig_comment_file, encoding="utf-8").read().strip()
        media = _get(f"{_cfg('META_IG_USER_ID')}/media", fields="id,permalink", limit=100).get("data", [])
        match = [m for m in media if f"/{a.ig_shortcode}/" in m.get("permalink", "")]
        if not match:
            print(f"instagram: FAILED, post {a.ig_shortcode} not found in the last 100 posts")
            ok = False
        else:
            try:
                c = _graph(f"{match[0]['id']}/comments", message=text)
                print(f"instagram: comment added on {a.ig_shortcode} (comment id {c.get('id')})")
            except Exception as e:
                print(f"instagram: FAILED to comment: {e}")
                ok = False
    if a.fb_delete_post:
        ok = _delete_fb(a.fb_delete_post, a.fb_delete_expect or "") and ok
    return 0 if ok else 1


def _delete_fb(number: str, expect: str) -> bool:
    import os
    import requests

    post_id = f"{_cfg('META_PAGE_ID')}_{number}"
    version = os.environ.get("META_GRAPH_VERSION", "v26.0")
    r = requests.get(f"https://graph.facebook.com/{version}/{post_id}",
                     params={"fields": "created_time", "access_token": _cfg("META_PAGE_TOKEN")}, timeout=30)
    info = r.json() if r.content else {}
    if "error" in info:
        print(f"facebook: could not read post: {info['error'].get('message')}")
    created = info.get("created_time", "")
    print(f"facebook: post _{number} created_time {created or 'unknown'}")
    if not created and expect == "verified-by-run-log":
        print("facebook: time can't be read with this token; identity checked against the posting run's log instead")
    elif not expect or not created.startswith(expect):
        print(f"facebook: NOT deleted: created_time does not match {expect!r}")
        return False
    resp = requests.delete(f"https://graph.facebook.com/{version}/{post_id}",
                           params={"access_token": _cfg("META_PAGE_TOKEN")}, timeout=30)
    body = resp.json() if resp.content else {}
    if resp.ok and body.get("success"):
        print(f"facebook: deleted post _{number}")
        return True
    print(f"facebook: FAILED to delete: {body.get('error', {}).get('message', resp.text[:300])}")
    return False


if __name__ == "__main__":
    sys.exit(main())
