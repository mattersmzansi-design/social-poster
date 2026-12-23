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
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
