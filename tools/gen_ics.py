# Tạo nhac-lich.ics: 5 nhắc giờ lặp lại để thêm vào app Lịch trên iPhone.
# Chạy: python tools/gen_ics.py   (ghi đè nhac-lich.ics ở thư mục gốc của repo)
from pathlib import Path

APP = 'https://theanhbee.github.io/hit-tho-app/'
START = '20261223'  # ngày bắt đầu lặp
TZ = 'Asia/Ho_Chi_Minh'
# (giờ, số phút, tiêu đề, quy tắc lặp, ghi chú, màn hình trong app, mã riêng)
EVENTS = [
    ('0630', 30, 'Tập nhẹ buổi sáng', 'FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR,SA',
     'T2, T4, T6: tạ nhẹ. T3, T5: đi bộ nhẹ. T7: đi bộ thong thả (tuỳ chọn). Bụng để mềm, không gồng, không nín thở.',
     '#gym', 'tap-nhe'),
    ('0715', 5, 'Thở 4–6 · 5 phút', 'FREQ=DAILY', 'Ngồi thẳng lưng. Hít vào 4 giây, thở ra 6 giây.', '#pacer/r46/5', 'tho-sang'),
    ('1230', 5, 'Thở 4–6 sau bữa trưa', 'FREQ=DAILY', 'Ngồi tựa lưng nhẹ, 5 phút.', '#pacer/r46/5', 'tho-trua'),
    ('2130', 3, 'Thở khung sườn 360°', 'FREQ=DAILY', 'Ngồi thẳng, hai tay ôm sườn dưới, 3 phút.', '#pacer/rib/3', 'tho-suon'),
    ('2245', 10, 'Thở 4–6 trước khi ngủ', 'FREQ=DAILY', 'Nằm ngửa hoặc nghiêng trái, 5–10 phút.', '#pacer/r46/10', 'tho-ngu'),
]


def esc(s):
    return s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')


def fold(line):
    # Dòng dài hơn 75 byte phải gập; không cắt giữa một ký tự UTF-8.
    out, cur, n = [], '', 0
    for ch in line:
        b = len(ch.encode('utf-8'))
        if n + b > 75:
            out.append(cur)
            cur, n = ch, 1 + b
        else:
            cur += ch
            n += b
    out.append(cur)
    return '\r\n '.join(out)


def end_time(hhmm, mins):
    t = int(hhmm[:2]) * 60 + int(hhmm[2:]) + mins
    return f'{t // 60:02d}{t % 60:02d}'


L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//hit-tho-app//nhac-gio//VI', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
     'X-WR-CALNAME:Hít Thở', f'X-WR-TIMEZONE:{TZ}',
     'BEGIN:VTIMEZONE', f'TZID:{TZ}', 'BEGIN:STANDARD', 'DTSTART:19700101T000000',
     'TZOFFSETFROM:+0700', 'TZOFFSETTO:+0700', 'TZNAME:+07', 'END:STANDARD', 'END:VTIMEZONE']
for hhmm, mins, title, rule, note, screen, uid in EVENTS:
    L += ['BEGIN:VEVENT', f'UID:hitho-{uid}@theanhbee.github.io', 'DTSTAMP:20261223T000000Z',
          f'DTSTART;TZID={TZ}:{START}T{hhmm}00', f'DTEND;TZID={TZ}:{START}T{end_time(hhmm, mins)}00',
          f'RRULE:{rule}', f'SUMMARY:{esc(title)}', f'DESCRIPTION:{esc(note + chr(10) + "Mở app: " + APP + screen)}',
          f'URL:{APP}{screen}', 'TRANSP:TRANSPARENT',
          'BEGIN:VALARM', 'ACTION:DISPLAY', f'DESCRIPTION:{esc(title)}', 'TRIGGER:-PT0M', 'END:VALARM',
          'END:VEVENT']
L.append('END:VCALENDAR')

out = Path(__file__).resolve().parent.parent / 'nhac-lich.ics'
out.write_bytes(('\r\n'.join(fold(x) for x in L) + '\r\n').encode('utf-8'))
print('wrote', out, len(EVENTS), 'events')
