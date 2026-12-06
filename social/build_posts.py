"""Life of P social (Instagram + Facebook Page): build the post plan and the post images.

- Worksheet posts: sheet 1 of every topic, re-framed from its Pinterest pin (800x1200, 2:3) to
  Instagram's 4:5 (1080x1350) and saved in social/posts/<topic>.jpg, served by the site at
  https://lifeofpworksheets.com/social/posts/<topic>.jpg so Make can fetch it.
- Reels: the lesson Shorts listed in social/shorts_snapshot.csv (copied from lifeofp-videos/tracker/shorts.csv).
  A reel needs a public MP4 link before it can post; until then its status is "Needs file".
Existing statuses, dates and links in social/bank.json are kept when the plan is rebuilt."""
import csv, json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://lifeofpworksheets.com"
BANK = os.path.join(HERE, "bank.json")
TAGS = {"Maths": "#class2maths", "English": "#class2english", "Science": "#class2science"}

def frame(pin, out):
    im = Image.open(pin).convert("RGB")
    bg = im.getpixel((6, 6))                       # pins have a flat brand colour border
    canvas = Image.new("RGB", (1080, 1350), bg)
    h = 1350; w = round(im.width * h / im.height)
    canvas.paste(im.resize((w, h), Image.LANCZOS), ((1080 - w) // 2, 0))
    canvas.save(out, quality=88, optimize=True, progressive=True)

def interleave(topics):
    by = {}
    for t in topics:
        by.setdefault(t["subject"], []).append(t)
    out, subs = [], list(by)
    while any(by.values()):
        for s in subs:
            if by[s]:
                out.append(by[s].pop(0))
    return out

def main():
    old = {}
    if os.path.exists(BANK):
        old = {p["id"]: p for p in json.load(open(BANK))["posts"]}
    topics = json.load(open(os.path.join(ROOT, "data", "topics.json")))
    posts = []
    for t in interleave(topics):
        pin = os.path.join(ROOT, "pins", f"{t['id']}-01.jpg")
        if not os.path.exists(pin):
            continue
        out = os.path.join(HERE, "posts", f"{t['id']}.jpg")
        if not os.path.exists(out):
            frame(pin, out)
        cap = (f"{t['name']}: free printable Class 2 / Grade 2 {t['subject']} worksheet ✏️\n"
               f"{t.get('about', '').strip()}\n"
               f"15 worksheets on this topic, plus a fun Life of P video 🎬\n"
               f"👉 Free at lifeofpworksheets.com (link in bio)\n"
               f"💬 Which topic should we make next?")
        posts.append({"id": "W-" + t["id"], "kind": "image", "topic": t["name"], "subject": t["subject"],
                      "status": "Ready to post", "image_url": f"{SITE}/social/posts/{t['id']}.jpg", "video_url": "",
                      "caption": cap, "hashtags": ["#lifeofp", "#grade2", TAGS.get(t["subject"], "#class2"), "#worksheets", "#homeschool"],
                      "publish_date": "", "instagram_url": "", "facebook_url": "", "notes": ""})
    for r in csv.DictReader(open(os.path.join(HERE, "shorts_snapshot.csv"))):
        sid = f"R-{r['Video ID']}-{int(r['Short #']):02d}"
        subj = r["Video ID"].split("-")[1] if r["Video ID"].count("-") > 1 else ""
        title = r["Title"].replace(" #shorts", "").strip()
        posts.append({"id": sid, "kind": "reel", "topic": title, "subject": subj, "status": "Needs file",
                      "image_url": "", "video_url": "", "source_file": r["File"], "youtube_short": r["YouTube Short URL"],
                      "caption": f"{title} 🎬\nFull lesson on YouTube: Life of P\n📄 Free worksheets: lifeofpworksheets.com (link in bio)",
                      "hashtags": ["#lifeofp", "#grade2", TAGS.get(subj, "#class2"), "#kidslearning", "#homeschool"],
                      "publish_date": "", "instagram_url": "", "facebook_url": "", "notes": "Needs a public MP4 link"})
    for p in posts:                                   # keep progress already recorded
        o = old.get(p["id"])
        if o:
            for k in ("status", "publish_date", "video_url", "instagram_url", "facebook_url", "notes"):
                if o.get(k):
                    p[k] = o[k]
    bank = {"account": {"name": "Life of P", "instagram": "pending (Varun to claim)", "facebook_page": "pending (Varun to create)",
                        "audience": "Parents and teachers of Class 2 / Grade 2 children",
                        "posting_plan": "Each day: 1 worksheet image post (12:00 Dubai) and 1 reel (18:00 Dubai), Instagram + Facebook Page; dates set once the accounts exist"},
            "statuses": ["Needs file", "Ready to post", "Posted", "Failed"], "posts": posts}
    json.dump(bank, open(BANK, "w"), indent=2, ensure_ascii=False)
    print(sum(p["kind"] == "image" for p in posts), "worksheet posts,", sum(p["kind"] == "reel" for p in posts), "reels")

if __name__ == "__main__":
    main()
