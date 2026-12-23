# Hít Thở — app tập thở cơ hoành + lịch gym

Kế hoạch, lịch tập và chương trình tập nhẹ: [KE_HOACH.md](KE_HOACH.md)

- Link app: **https://theanhbee.github.io/hit-tho-app/**. Mở bằng Safari → Chia sẻ → Thêm vào MH chính. Sau đó app chạy được cả khi không có mạng (`sw.js` + `manifest.webmanifest`).
- Một file `index.html` (HTML/CSS/JS), dữ liệu lưu trong máy (`localStorage`).

## Trạng thái (v3)
- Bài thở: vòng thở 4–6 / 4–7 / 4–8, khung sườn 360°, Thở SOS 3 nhịp, chuông báo chuyển pha, giữ màn hình sáng.
- Giao diện kiểu app gốc iPhone: Sáng / Tối / Tự động, giờ thật, lịch theo thứ trong tuần, tick lịch trong ngày, ghi giấc ngủ sáng sớm.
- Chương trình tập nhẹ 4 tuần đầu: tạ nhẹ T2 / T4 / T6, đi bộ T3 / T5 (T7 tuỳ chọn), không bài nào ép hay tì vào bụng. Màn tập có nút "Tức bụng · bỏ bài". Cường độ sẽ nâng dần sau.
- Tiến độ: số liệu thật từ nhật ký trên máy (phút thở mỗi ngày, nhịp tim trước/sau, buổi tạ, giấc ngủ, số lần tức bụng, mức tạ, 15 buổi gần nhất).
- Nhắc giờ: `nhac-lich.ics` thêm 5 sự kiện lặp lại vào app Lịch của iPhone (Cài đặt → Thêm 5 nhắc giờ vào app Lịch → Thêm tất cả). Đổi giờ: sửa rồi chạy `python tools/gen_ics.py`.

## Xem thử trên máy tính với giờ giả
`index.html?now=2026-12-24T06:18&theme=dark#gym`: `now` đặt giờ, `theme` ép Sáng/Tối, sau `#` là màn hình (`home`, `lib`, `gym`, `ses/3`, `play`, `pacer/r46/5`, `sos`, `check`, `prog`, `settings`).
