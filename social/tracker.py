"""Rebuild social/tracker/Life of P Social Tracker.xlsx from social/bank.json (the bank is the source of truth)."""
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

HERE = os.path.dirname(os.path.abspath(__file__))
bank = json.load(open(os.path.join(HERE, "bank.json")))
HEAD = "F59E0B"
FILL = {"Needs file": "E5E7EB", "Ready to post": "FEF3C7", "Posted": "DCFCE7", "Failed": "FEE2E2"}
SUBJ = {"Maths": "DBEAFE", "English": "DCFCE7", "Science": "FFEDD5"}
thin = Side(style="thin", color="D1D5DB"); B = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook(); s = wb.active; s.title = "Summary"
a = bank["account"]
s["A1"] = "Life of P: Instagram + Facebook tracker"; s["A1"].font = Font(bold=True, size=16, color="B45309")
rows = [("Instagram", a["instagram"]), ("Facebook Page", a["facebook_page"]), ("Audience", a["audience"]),
        ("Posting plan", a["posting_plan"]), ("", ""), ("Status", "Worksheet posts", "Reels")]
for i, r in enumerate(rows, 3):
    for j, v in enumerate(r, 1):
        s.cell(i, j, v).font = Font(bold=(j == 1 or i == 3 + len(rows) - 1))
r0 = 3 + len(rows)
for i, st in enumerate(bank["statuses"]):
    s.cell(r0 + i, 1, st).fill = PatternFill("solid", fgColor=FILL[st])
    s.cell(r0 + i, 2, f'=COUNTIF(\'Worksheet posts\'!E:E,"{st}")')
    s.cell(r0 + i, 3, f'=COUNTIF(Reels!E:E,"{st}")')
for c, w in zip("ABC", (18, 70, 14)):
    s.column_dimensions[c].width = w

def sheet(name, kind, head, widths, vals):
    ws = wb.create_sheet(name)
    for c, (h, w) in enumerate(zip(head, widths), 1):
        cell = ws.cell(1, c, h); cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor=HEAD); cell.border = B
        ws.column_dimensions[cell.column_letter].width = w
    items = [p for p in bank["posts"] if p["kind"] == kind]
    for r, p in enumerate(items, 2):
        for c, v in enumerate(vals(r - 1, p), 1):
            cell = ws.cell(r, c, v); cell.border = B; cell.alignment = Alignment(vertical="top", wrap_text=c in (3, 7))
        ws.cell(r, 5).fill = PatternFill("solid", fgColor=FILL.get(p["status"], "FFFFFF"))
        ws.cell(r, 4).fill = PatternFill("solid", fgColor=SUBJ.get(p["subject"], "FFFFFF"))
    ws.freeze_panes = "C2"; ws.auto_filter.ref = f"A1:{ws.cell(1, len(head)).column_letter}{len(items) + 1}"

sheet("Worksheet posts", "image",
      ["#", "ID", "Topic", "Subject", "Status", "Publish date", "Caption", "Hashtags", "Image link", "Instagram link", "Facebook link", "Notes"],
      [5, 34, 36, 10, 14, 13, 60, 46, 40, 26, 26, 26],
      lambda n, p: [n, p["id"], p["topic"], p["subject"], p["status"], p["publish_date"], p["caption"], " ".join(p["hashtags"]),
                    p["image_url"], p["instagram_url"], p["facebook_url"], p["notes"]])
sheet("Reels", "reel",
      ["#", "ID", "Title", "Subject", "Status", "Publish date", "Caption", "Hashtags", "Video link", "YouTube Short", "Source file", "Instagram link", "Facebook link", "Notes"],
      [5, 40, 44, 10, 14, 13, 50, 46, 30, 30, 40, 26, 26, 26],
      lambda n, p: [n, p["id"], p["topic"], p["subject"], p["status"], p["publish_date"], p["caption"], " ".join(p["hashtags"]),
                    p["video_url"], p.get("youtube_short", ""), p.get("source_file", ""), p["instagram_url"], p["facebook_url"], p["notes"]])
os.makedirs(os.path.join(HERE, "tracker"), exist_ok=True)
wb.save(os.path.join(HERE, "tracker", "Life of P Social Tracker.xlsx")); print("tracker saved")
