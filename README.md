# Hít Thở — app tập thở cơ hoành + lịch gym

Kế hoạch, lịch tập và chương trình gym: [KE_HOACH.md](KE_HOACH.md)

- Link app: **https://theanhbee.github.io/hit-tho-app/**. Mở bằng Safari → Chia sẻ → Thêm vào MH chính. Sau đó app chạy được cả khi không có mạng (`sw.js` + `manifest.webmanifest`).
- Một file `index.html` (HTML/CSS/JS), dữ liệu lưu trong máy (`localStorage`).

## Trạng thái (bản demo giao diện v2, kiểu app gốc iPhone)
- Chạy thật: vòng thở 4–6 / 4–7 / 4–8, thở khung sườn 360°, Thở SOS 3 nhịp, chuông báo chuyển pha, giữ màn hình sáng, đổi Sáng / Tối / Tự động, giờ thật và lịch theo thứ trong tuần, tick lịch trong ngày, ghi giấc ngủ sáng sớm, buổi tập gym (từng bài, từng hiệp, mức tạ, nghỉ giữa hiệp có dẫn thở), form tự kiểm tra sau buổi thở.
- Còn dữ liệu mẫu: trang Tiến độ.
- Chưa làm: nhắc lịch (12:30, 21:30, 22:45).

## Xem thử trên máy tính với giờ giả
`index.html?now=2026-12-24T06:18&theme=dark#gym`: `now` đặt giờ, `theme` ép Sáng/Tối, sau `#` là màn hình (`home`, `lib`, `gym`, `ses/3`, `play`, `pacer/r46/5`, `sos`, `check`, `prog`, `settings`).
