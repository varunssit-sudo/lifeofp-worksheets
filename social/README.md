# Life of P on Instagram + Facebook

Posts the worksheets and the lesson Shorts to the Life of P Instagram account and Facebook Page (both pending:
Varun to create). Kept apart from the worksheet site and its nightly agent: everything lives in `social/`.

| Path | What it holds |
|---|---|
| `bank.json` | The post plan: 94 worksheet posts (sheet 1 of each topic) + 268 reels (lesson Shorts). Source of truth. |
| `tracker/Life of P Social Tracker.xlsx` | Rebuilt from the bank (Summary, Worksheet posts, Reels). |
| `posts/<topic>.jpg` | Worksheet post images, 1080x1350 (Instagram 4:5), made from the Pinterest pins; served at `https://lifeofpworksheets.com/social/posts/<topic>.jpg`. |
| `shorts_snapshot.csv` | Copy of `lifeofp-videos/tracker/shorts.csv` (the Shorts list). |
| `build_posts.py` | Rebuilds the plan and any missing images; keeps statuses, dates and links already recorded. |

**Plan:** each day 1 worksheet post (12:00 Dubai) + 1 reel (18:00 Dubai), to Instagram and the Facebook Page.
Audience: parents and teachers of Class 2 / Grade 2 children. Subjects alternate (Maths, English, Science).
**Statuses:** Needs file → Ready to post → Posted (or Failed).
**Reels:** the Shorts files are in OneDrive (`3. Kids Video/Shorts/...`), not on GitHub, so each reel needs a public
MP4 link before it can post ("Needs file").
**Posting:** through the shared Make.com scenario (one scenario, a route per brand), wired up once the accounts exist.
