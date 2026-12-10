# events.py → school/data.js, school/school.ics 만들기
# 사용: python3 build.py /path/to/mom-apps
import json, sys, datetime as dt, hashlib
from events import E, UPDATED

root = sys.argv[1]
out = f"{root}/school"

with open(f"{out}/data.js", "w", encoding="utf-8") as f:
    f.write("// 자동 생성 파일 — 고칠 땐 events.py를 고치고 build.py를 다시 돌릴 것\n")
    f.write(f"window.UPDATED = {json.dumps(UPDATED)};\n")
    f.write("window.EVENTS = " + json.dumps(E, ensure_ascii=False, indent=0) + ";\n")

# 캘린더 파일: 업데이트 날짜 이후 일정만
def esc(s): return s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")
lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//mom-apps//school//KO",
         "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:1학년 학교 일정",
         "X-WR-TIMEZONE:Asia/Seoul"]
stamp = dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
for ev in E:
    end = ev.get("e", ev["s"])
    if end < UPDATED: continue
    s = dt.date.fromisoformat(ev["s"]); e = dt.date.fromisoformat(end) + dt.timedelta(days=1)
    desc = " / ".join(x for x in [ev.get("t", ""), ev.get("n", ""), "대상: " + ev.get("w", "")] if x)
    uid = hashlib.md5((ev["s"] + ev["title"]).encode()).hexdigest()
    lines += ["BEGIN:VEVENT", f"UID:{uid}@mom-apps", f"DTSTAMP:{stamp}",
              f"DTSTART;VALUE=DATE:{s:%Y%m%d}", f"DTEND;VALUE=DATE:{e:%Y%m%d}",
              "SUMMARY:" + esc(ev["title"]), "DESCRIPTION:" + esc(desc), "END:VEVENT"]
lines.append("END:VCALENDAR")
with open(f"{out}/school.ics", "w", encoding="utf-8", newline="") as f:
    f.write("\r\n".join(lines) + "\r\n")
print("ok", len(E))
